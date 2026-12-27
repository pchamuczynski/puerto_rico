#!/usr/bin/env python3
"""Train the neural-network bot to copy recorded decisions (imitation learning).

    .venv/bin/python tools/nn_train.py nn_data/*.jsonl.gz --out nn_model.npz

Input: decision recordings of tools/selfplay.py --record. Every role, building
and plantation choice becomes a training example. For role choices of the
search bots the target mixes the move played with the search's value of every
role (--soft). The value head learns the final score margin (my score minus
the best opponent's, in tens of VP). The games are split by seed into training
and validation data; the report shows how often the network picks the
teacher's move on unseen games.
"""
import os
# one math thread per process: the parallel games already use the cores we allow
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, "1")
import argparse
import gzip
import json
import os
import sys
import time

import numpy as np
import torch
import torch.nn as nn

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from neural import encode, option_mask, choice_index, HEADS  # noqa: E402

KINDS = list(HEADS)


def load(paths, role_min_level, versions):
    """Arrays per decision kind: x, mask, target, soft target (roles), value, seed."""
    data = {k: {"x": [], "mask": [], "y": [], "soft": [], "value": [], "seed": []} for k in KINDS}
    games = 0
    for path in paths:
        with gzip.open(path, "rt") as f:
            for line in f:
                g = json.loads(line)
                games += 1
                final = g["final"]
                for name, p in g["players"].items():
                    if versions and p["version"] not in versions:
                        continue
                    best_other = max(v for n, v in final.items() if n != name)
                    margin = (final[name] - best_other) / 10.0
                    for d in p["decisions"]:
                        kind = d["kind"]
                        if kind == "role" and p["level"] < role_min_level:
                            continue
                        if kind == "plant" and d["choice"] is None:
                            continue
                        if len(d["options"]) < (1 if kind == "build" else 2):
                            continue
                        mask = option_mask(kind, d["options"])
                        y = choice_index(kind, d["choice"])
                        soft = np.zeros(len(mask), dtype=np.float32)
                        if "values" in d:
                            for r, v in zip(d["options"], d["values"]):
                                soft[choice_index("role", r)] = v
                        t = data[kind]
                        t["x"].append(encode(d["state"]))
                        t["mask"].append(mask)
                        t["y"].append(y)
                        t["soft"].append(soft if "values" in d else np.full(len(mask), np.nan, dtype=np.float32))
                        t["value"].append(margin)
                        t["seed"].append(g["seed"])
    out = {}
    for k, t in data.items():
        if t["x"]:
            out[k] = {key: np.asarray(v) for key, v in t.items()}
    return out, games


class Net(nn.Module):
    def __init__(self, n_in, hidden, layers, dropout):
        super().__init__()
        trunk, size = [], n_in
        for _ in range(layers):
            trunk.append(nn.Linear(size, hidden))
            size = hidden
        self.trunk = nn.ModuleList(trunk)
        self.drop = nn.Dropout(dropout)
        self.heads = nn.ModuleDict({k: nn.Linear(hidden, n) for k, n in HEADS.items()})
        self.value = nn.Linear(hidden, 1)
        self.register_buffer("mean", torch.zeros(n_in))
        self.register_buffer("std", torch.ones(n_in))

    def hidden(self, x):
        h = (x - self.mean) / self.std
        for layer in self.trunk:
            h = self.drop(torch.relu(layer(h)))
        return h

    def forward(self, kind, x):
        h = self.hidden(x)
        return self.heads[kind](h), self.value(h).squeeze(-1)


def export(net, path):
    arrays = {"mean": net.mean.numpy(), "std": net.std.numpy()}
    for i, layer in enumerate(net.trunk):
        arrays[f"trunk{i}.w"] = layer.weight.detach().numpy().T.copy()
        arrays[f"trunk{i}.b"] = layer.bias.detach().numpy().copy()
    for k, head in net.heads.items():
        arrays[f"{k}.w"] = head.weight.detach().numpy().T.copy()
        arrays[f"{k}.b"] = head.bias.detach().numpy().copy()
    arrays["value.w"] = net.value.weight.detach().numpy().T.copy()
    arrays["value.b"] = net.value.bias.detach().numpy().copy()
    np.savez(path, **arrays)


def soft_target(t, temperature, mix):
    """Training target: (1 - mix) * the move played + mix * softmax(search values / temperature)."""
    n = len(t["y"])
    target = np.zeros_like(t["mask"], dtype=np.float32)
    target[np.arange(n), t["y"]] = 1.0
    has = ~np.isnan(t["soft"]).any(axis=1)
    if mix > 0 and has.any():
        v = np.where(t["mask"][has], t["soft"][has], -np.inf) / temperature
        v -= v.max(axis=1, keepdims=True)
        p = np.exp(v)
        p /= p.sum(axis=1, keepdims=True)
        target[has] = (1 - mix) * target[has] + mix * p
    return target


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default="nn_model.npz")
    ap.add_argument("--init", default="", help="start from these weights (.pt saved next to an earlier model)")
    ap.add_argument("--role-min-level", type=int, default=6, help="only learn role choices of bots at this level or higher")
    ap.add_argument("--versions", default="", help="only learn from these heuristics versions (comma separated)")
    ap.add_argument("--hidden", type=int, default=256)
    ap.add_argument("--layers", type=int, default=2)
    ap.add_argument("--dropout", type=float, default=0.1)
    ap.add_argument("--epochs", type=int, default=40)
    ap.add_argument("--batch", type=int, default=256)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--wd", type=float, default=1e-4)
    ap.add_argument("--soft", type=float, default=0.5, help="share of the search values in the role target")
    ap.add_argument("--soft-temp", type=float, default=1.0)
    ap.add_argument("--value-weight", type=float, default=0.5)
    ap.add_argument("--val-share", type=float, default=0.1)
    ap.add_argument("--threads", type=int, default=max(1, (os.cpu_count() or 1) - 2))
    args = ap.parse_args()
    torch.set_num_threads(args.threads)
    torch.manual_seed(0)

    start = time.time()
    data, games = load(args.files, args.role_min_level, set(v for v in args.versions.split(",") if v))
    print(f"{games} games: " + ", ".join(f"{k} {len(t['y'])}" for k, t in data.items())
          + f" decisions ({time.time() - start:.0f}s)")
    rng = np.random.default_rng(0)
    seeds = np.unique(np.concatenate([t["seed"] for t in data.values()]))
    val_seeds = set(rng.choice(seeds, max(1, int(len(seeds) * args.val_share)), replace=False).tolist())
    split = {}
    for k, t in data.items():
        is_val = np.array([s in val_seeds for s in t["seed"]])
        target = soft_target(t, args.soft_temp, args.soft)
        for part, sel in (("train", ~is_val), ("val", is_val)):
            split[(k, part)] = {"x": torch.tensor(t["x"][sel]), "mask": torch.tensor(t["mask"][sel]),
                                "y": torch.tensor(t["y"][sel]), "target": torch.tensor(target[sel]),
                                "value": torch.tensor(t["value"][sel], dtype=torch.float32)}

    n_in = next(iter(data.values()))["x"].shape[1]
    net = Net(n_in, args.hidden, args.layers, args.dropout)
    all_x = torch.cat([split[(k, "train")]["x"] for k in data])
    net.mean.copy_(all_x.mean(0))
    net.std.copy_(all_x.std(0).clamp(min=0.1))
    if args.init:
        net.load_state_dict(torch.load(args.init))
    opt = torch.optim.AdamW(net.parameters(), lr=args.lr, weight_decay=args.wd)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, args.epochs)

    def run(part, train):
        net.train(train)
        stats = {}
        for k in data:
            d = split[(k, part)]
            n = len(d["y"])
            if n == 0:
                continue
            order = torch.randperm(n) if train else torch.arange(n)
            loss_sum = correct = vloss = 0.0
            for i in range(0, n, args.batch):
                idx = order[i:i + args.batch]
                with torch.set_grad_enabled(train):
                    logits, value = net(k, d["x"][idx])
                    logits = logits.masked_fill(~d["mask"][idx], -1e9)
                    ce = -(d["target"][idx] * torch.log_softmax(logits, -1)).sum(-1).mean()
                    mse = ((value - d["value"][idx]) ** 2).mean()
                    loss = ce + args.value_weight * mse
                    if train:
                        opt.zero_grad()
                        loss.backward()
                        opt.step()
                loss_sum += ce.item() * len(idx)
                vloss += mse.item() * len(idx)
                correct += (logits.argmax(-1) == d["y"][idx]).sum().item()
            stats[k] = (loss_sum / n, correct / n, vloss / n)
        return stats

    best, best_state = -1.0, None
    for epoch in range(1, args.epochs + 1):
        run("train", True)
        sched.step()
        val = run("val", False)
        score = sum(acc for _, acc, _ in val.values()) / len(val)
        if score > best:
            best, best_state = score, {k: v.clone() for k, v in net.state_dict().items()}
        if epoch % 5 == 0 or epoch == 1 or epoch == args.epochs:
            print(f"epoch {epoch:3d}  validation: " + "  ".join(
                f"{k} {100 * acc:.1f}% (loss {loss:.3f})" for k, (loss, acc, _) in val.items())
                  + f"  value mse {next(iter(val.values()))[2]:.3f}", flush=True)
    net.load_state_dict(best_state)
    val = run("val", False)
    print("best: " + "  ".join(f"{k} {100 * acc:.1f}%" for k, (_, acc, _) in val.items())
          + " of the teacher's moves on unseen games")
    export(net, args.out)
    torch.save(net.state_dict(), os.path.splitext(args.out)[0] + ".pt")
    print(f"saved {args.out} ({time.time() - start:.0f}s)")


if __name__ == "__main__":
    main()
