#!/usr/bin/env python3
"""Improve the neural-network bot by self-play (policy gradient, value baseline).

    .venv/bin/python tools/nn_selfplay.py --init nn_model.pt --out nn_rl --iterations 50

Every iteration plays --games games in parallel (all cores but two). In each
game one or two seats are the learner (the current network, sampling its
moves); the other seats are drawn from the opponent pool: the heuristic bot
(level 3), older versions of the network, and the search bot at level 4.
After the games, every learner move is pushed up or down by how the game
ended for that player (score margin + win bonus) compared with what the
value head expected. A small imitation term (--anchor) keeps the network
close to the teacher's recorded moves, so it does not forget what it copied.

Every --eval-every iterations the greedy network plays --eval-games games
against 3 copies of a fixed benchmark (level 3 and level 4 by default) and the
result is logged; the best network so far is kept as <out>/best.npz.
"""
import os
# one math thread per process: the parallel games already use the cores we allow
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, "1")
import argparse
import json
import os
import random
import sys
import time
from multiprocessing import Pool

import numpy as np
import torch

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ai import create_ai, load_heuristics  # noqa: E402
from game import Game  # noqa: E402
from neural import NeuralAI, load_net  # noqa: E402
import nn_train  # noqa: E402

WIN_BONUS = 0.5    # reward = (my score - best opponent) / 10 + WIN_BONUS for a win
LEVEL4_SIMS = (60, 60)


def outcome(scores, name):
    best_other = max(v for n, v in scores.items() if n != name)
    reward = (scores[name] - best_other) / 10.0
    if scores[name] > best_other:
        reward += WIN_BONUS
    elif scores[name] < best_other:
        reward -= WIN_BONUS / 3
    return reward


def make_player(spec, seed, heuristics, trace=None):
    kind, arg = spec
    if kind == "learner":
        return NeuralAI(model=arg, temperature=1.0, rng=random.Random(seed), heuristics=heuristics, trace=trace)
    if kind == "net":
        return NeuralAI(model=arg, temperature=0.0, rng=random.Random(seed), heuristics=heuristics)
    if kind == "level":
        sims = LEVEL4_SIMS if arg >= 4 else (None, None)
        sims = {4: (60, 60), 5: (400, 150), 6: (1500, 500)}.get(arg, sims)
        return create_ai(arg, seed=seed, simulations=sims[0], endgame_simulations=sims[1], heuristics=heuristics)
    raise ValueError(spec)


def play(job):
    """One game. specs: one per seat. Returns the scores and the learners' traces with rewards."""
    seed, specs = job
    random.seed(seed)
    heuristics = load_heuristics()
    names = [f"P{i}" for i in range(len(specs))]
    traces, players = {}, {}
    for i, (name, spec) in enumerate(zip(names, specs)):
        trace = [] if spec[0] == "learner" else None
        players[name] = make_player(spec, seed * 10 + i, heuristics, trace)
        if trace is not None:
            traces[name] = trace
    game = Game(players)
    _, scores = game.play(verbose=False)
    samples = []
    for name, trace in traces.items():
        r = outcome(scores, name)
        samples += [(kind, x, mask, index, r) for kind, x, mask, index in trace]
    return {"scores": scores, "specs": specs, "samples": samples}


def evaluate(pool, model, bench, games, seed0):
    """Greedy network in one seat (rotated) vs 3 copies of a benchmark: win share and VP margin."""
    jobs = []
    for i in range(games):
        specs = [bench] * 4
        specs[i % 4] = ("net", model)
        jobs.append((seed0 + i, specs))
    wins = margin = 0.0
    for res in pool.imap_unordered(play, jobs):
        seat = next(i for i, s in enumerate(res["specs"]) if s[0] == "net")
        scores = res["scores"]
        me = scores[f"P{seat}"]
        others = [v for n, v in scores.items() if n != f"P{seat}"]
        top = max(scores.values())
        if me == top:
            wins += 1.0 / sum(1 for v in scores.values() if v == top)
        margin += me - sum(others) / len(others)
    return wins / games, margin / games


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--init", required=True, help="the imitation-trained network (.pt from nn_train.py)")
    ap.add_argument("--anchor-data", nargs="*", default=[], help="recorded decisions for the imitation term")
    ap.add_argument("--anchor", type=float, default=0.3, help="weight of the imitation term")
    ap.add_argument("--out", default="nn_rl")
    ap.add_argument("--iterations", type=int, default=50)
    ap.add_argument("--games", type=int, default=240)
    ap.add_argument("--lr", type=float, default=3e-5)
    ap.add_argument("--entropy", type=float, default=0.01)
    ap.add_argument("--level4-share", type=float, default=0.15, help="share of opponent seats that are level 4")
    ap.add_argument("--eval-every", type=int, default=5)
    ap.add_argument("--eval-games", type=int, default=120)
    ap.add_argument("--bench", default="3,4", help="benchmark levels for the evaluation")
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 1) - 2))
    ap.add_argument("--seed", type=int, default=500000)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    torch.set_num_threads(max(1, args.workers))

    state = torch.load(args.init)
    n_in = state["mean"].shape[0]
    hidden = state["trunk.0.weight"].shape[0]
    layers = sum(1 for k in state if k.startswith("trunk.") and k.endswith(".weight"))
    net = nn_train.Net(n_in, hidden, layers, dropout=0.0)
    net.load_state_dict(state)
    opt = torch.optim.Adam(net.parameters(), lr=args.lr)

    anchor = None
    if args.anchor_data and args.anchor > 0:
        data, _ = nn_train.load(args.anchor_data, 6, set())
        anchor = {k: {"x": torch.tensor(t["x"]), "mask": torch.tensor(t["mask"]), "y": torch.tensor(t["y"])}
                  for k, t in data.items()}

    def save(tag):
        path = os.path.join(args.out, f"{tag}.npz")
        nn_train.export(net, path)
        return path

    log = open(os.path.join(args.out, "log.jsonl"), "a")
    current = save("iter0")
    pool_models = [current]
    benches = [("level", int(b)) for b in args.bench.split(",") if b]
    best_score = None
    seed = args.seed
    with Pool(args.workers) as pool:
        def run_eval(it, model):
            nonlocal best_score
            result = {}
            for b in benches:
                share, margin = evaluate(pool, model, b, args.eval_games, 900000 + 1000 * b[1])
                result[f"level{b[1]}"] = [round(share, 3), round(margin, 2)]
            score = sum(v[0] for v in result.values())
            if best_score is None or score > best_score:
                best_score = score
                nn_train.export(net, os.path.join(args.out, "best.npz"))
                torch.save(net.state_dict(), os.path.join(args.out, "best.pt"))
            print(f"iteration {it}: eval " + "  ".join(f"vs {k}: win share {100 * v[0]:.1f}%, "
                                                        f"{v[1]:+.2f} VP" for k, v in result.items()), flush=True)
            log.write(json.dumps({"iteration": it, "eval": result}) + "\n")
            log.flush()

        run_eval(0, current)
        for it in range(1, args.iterations + 1):
            start = time.time()
            rng = random.Random(seed)
            jobs = []
            for g in range(args.games):
                specs = []
                learners = rng.choice([1, 2])
                for s in range(4):
                    if s < learners:
                        specs.append(("learner", current))
                    elif rng.random() < args.level4_share:
                        specs.append(("level", 4))
                    elif rng.random() < 0.5:
                        specs.append(("level", 3))
                    else:
                        specs.append(("net", rng.choice(pool_models)))
                rng.shuffle(specs)
                jobs.append((seed + g, specs))
            seed += args.games
            samples = []
            learner_rewards = []
            for res in pool.imap_unordered(play, jobs):
                samples += res["samples"]
                for i, s in enumerate(res["specs"]):
                    if s[0] == "learner":
                        learner_rewards.append(outcome(res["scores"], f"P{i}"))

            # policy-gradient update, one pass over the samples per decision kind
            net.train()
            stats = {}
            for kind in ("role", "build", "plant"):
                rows = [s for s in samples if s[0] == kind]
                if not rows:
                    continue
                x = torch.tensor(np.stack([r[1] for r in rows]))
                mask = torch.tensor(np.stack([r[2] for r in rows]))
                a = torch.tensor([r[3] for r in rows])
                ret = torch.tensor([r[4] for r in rows], dtype=torch.float32)
                perm = torch.randperm(len(rows))
                for i in range(0, len(rows), 512):
                    idx = perm[i:i + 512]
                    logits, value = net(kind, x[idx])
                    logits = logits.masked_fill(~mask[idx], -1e9)
                    logp = torch.log_softmax(logits, -1)
                    adv = (ret[idx] - value).detach()
                    pg = -(adv * logp.gather(1, a[idx, None]).squeeze(1)).mean()
                    probs = logp.exp()
                    entropy = -(probs * logp.masked_fill(~mask[idx], 0.0)).sum(-1).mean()
                    vloss = ((value - ret[idx]) ** 2).mean()
                    loss = pg + 0.5 * vloss - args.entropy * entropy
                    if anchor is not None and kind in anchor:
                        t = anchor[kind]
                        j = torch.randint(0, len(t["y"]), (len(idx),))
                        al, _ = net(kind, t["x"][j])
                        al = al.masked_fill(~t["mask"][j], -1e9)
                        loss = loss + args.anchor * torch.nn.functional.cross_entropy(al, t["y"][j])
                    opt.zero_grad()
                    loss.backward()
                    torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0)
                    opt.step()
                stats[kind] = len(rows)
            current = save(f"iter{it}")
            if it % 5 == 0:
                pool_models.append(current)
                pool_models = pool_models[-6:]
            mean_r = sum(learner_rewards) / max(1, len(learner_rewards))
            print(f"iteration {it}: {len(jobs)} games, {sum(stats.values())} learner moves, "
                  f"mean reward {mean_r:+.3f}, {time.time() - start:.0f}s", flush=True)
            log.write(json.dumps({"iteration": it, "reward": mean_r, "moves": stats}) + "\n")
            log.flush()
            if it % args.eval_every == 0:
                run_eval(it, current)


if __name__ == "__main__":
    main()
