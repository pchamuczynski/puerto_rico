"""Neural-network bot: board state in, move out.

The network makes the strategic decisions (which role, which building, which
plantation); colonist placement, selling, shipping and storage stay with the
heuristic rules of the other bots. Training (tools/nn_train.py) uses PyTorch;
playing only needs numpy, so the game runs without PyTorch installed.

    encode(snapshot)  -> input vector (see nnstate.snapshot)
    NeuralAI          -> the player, loads the weights from nn_model.npz
"""
import os

import numpy as np

from ai import HeuristicAI, load_heuristics
from nnstate import ROLES, BUILDINGS, PLANTATIONS, CROPS, snapshot

MODEL_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nn_model.npz")

ROLE_INDEX = {r: i for i, r in enumerate(ROLES)}
BUILD_INDEX = {b: i for i, b in enumerate(BUILDINGS)}       # "none" = len(BUILDINGS)
PLANT_INDEX = {p: i for i, p in enumerate(PLANTATIONS)}
CROP_INDEX = {c: i for i, c in enumerate(CROPS)}
N_ROLE, N_BUILD, N_PLANT = len(ROLES), len(BUILDINGS) + 1, len(PLANTATIONS)
HEADS = {"role": N_ROLE, "build": N_BUILD, "plant": N_PLANT}
MAX_PLAYERS = 4


def _player_features(p):
    f = [p["money"] / 10, p["vp"] / 30, p["score"] / 60, p["workers"] / 20, p["unemployed"] / 5,
         p["free_spaces"] / 12]
    for name in PLANTATIONS:
        total, active = p["plantations"].get(name, (0, 0))
        f += [total / 6, active / 6]
    for name in BUILDINGS:
        if name in p["buildings"]:
            f += [1.0, min(1.0, p["buildings"][name] / 1.0), p["buildings"][name] / 3]
        else:
            f += [0.0, 0.0, 0.0]
    f += [p["crops"].get(c, 0) / 5 for c in CROPS]
    f += [p["production"].get(c, 0) / 5 for c in CROPS]
    f += [1.0 if p["role"] == r else 0.0 for r in ROLES]
    return f


def encode(s):
    """The input vector for snapshot s (always seen from s["me"])."""
    city = s["city"]
    order = s["order"]
    f = [s["round"] / 20, s["rounds_left"] / 16, city["points"] / 100, city["colonists"] / 75,
         city["ship_colonists"] / 10, city["quarries"] / 8, len(order) / 5]
    for r in ROLES:
        f += [1.0 if r in city["roles"] else 0.0, city["roles"].get(r, 0) / 3]
    f += [city["buildings"].get(b, 0) / 3 for b in BUILDINGS]
    face_up = [0] * len(PLANTATIONS)
    for p in city["face_up"]:
        face_up[PLANT_INDEX[p]] += 1
    f += [n / 5 for n in face_up[:5]]
    f += [city["deck"].get(p, 0) / 12 for p in PLANTATIONS[:5]]
    f += [city["supply"].get(c, 0) / 12 for c in CROPS]
    f += [city["market"].count(c) / 4 for c in CROPS] + [len(city["market"]) / 4]
    for capacity, crop, amount in city["ships"][:3]:
        f += [capacity / 8, amount / capacity, 1.0 if crop is None else 0.0]
        f += [1.0 if crop == c else 0.0 for c in CROPS]
    for who in ("selector", "governor"):
        f += [1.0 if i < len(order) and order[i] == s[who] else 0.0 for i in range(MAX_PLAYERS)]
    blank = None
    for i in range(MAX_PLAYERS):
        if i < len(order):
            pf = _player_features(s["players"][order[i]])
            blank = blank or [0.0] * len(pf)
            f += pf
        else:
            f += blank or []
    return np.asarray(f, dtype=np.float32)


def option_mask(kind, options):
    """Legal-move mask for a decision; options as recorded (names, or [name, price] for buildings)."""
    mask = np.zeros(HEADS[kind], dtype=bool)
    if kind == "role":
        for r in options:
            mask[ROLE_INDEX[r]] = True
    elif kind == "build":
        for b, _price in options:
            mask[BUILD_INDEX[b]] = True
        mask[N_BUILD - 1] = True   # building nothing is always allowed
    else:
        for p in options:
            mask[PLANT_INDEX[p]] = True
    return mask


def choice_index(kind, choice):
    if kind == "role":
        return ROLE_INDEX[choice]
    if kind == "build":
        return N_BUILD - 1 if choice is None else BUILD_INDEX[choice]
    return PLANT_INDEX[choice]


class NumpyNet:
    """Forward pass of the trained network (a shared trunk and one head per decision)."""

    def __init__(self, path=MODEL_FILE):
        data = np.load(path)
        self.trunk = []
        i = 0
        while f"trunk{i}.w" in data:
            self.trunk.append((data[f"trunk{i}.w"], data[f"trunk{i}.b"]))
            i += 1
        self.heads = {k: (data[f"{k}.w"], data[f"{k}.b"]) for k in list(HEADS) + ["value"]}
        self.mean, self.std = data["mean"], data["std"]

    def hidden(self, x):
        h = (x - self.mean) / self.std
        for w, b in self.trunk:
            h = np.maximum(0.0, h @ w + b)
        return h

    def logits(self, kind, x):
        w, b = self.heads[kind]
        return self.hidden(x) @ w + b

    def value(self, x):
        w, b = self.heads["value"]
        return float((self.hidden(x) @ w + b)[0])


_NETS = {}


def load_net(path=MODEL_FILE):
    if path not in _NETS:
        _NETS[path] = NumpyNet(path)
    return _NETS[path]


class NeuralAI(HeuristicAI):
    """Roles, buildings and plantations from the network; the rest from the heuristics.
    temperature 0 plays the best move; > 0 samples (self-play training)."""

    def __init__(self, model=MODEL_FILE, temperature=0.0, rng=None, label="Neural network", heuristics=None,
                 trace=None):
        super().__init__(epsilon=0.0, rng=rng, label=label,
                         heuristics=heuristics if heuristics is not None else load_heuristics())
        self.net = load_net(model) if isinstance(model, str) else model
        self.temperature = temperature
        self.trace = trace      # list: (kind, x, mask, index) of every network decision, for training

    def _pick(self, kind, mask):
        x = encode(snapshot(self.game, self.name))
        logits = np.where(mask, self.net.logits(kind, x), -np.inf)
        if self.temperature > 0:
            z = (logits - logits.max()) / self.temperature
            p = np.exp(z)
            p /= p.sum()
            index = int(self.rng.choices(range(len(p)), weights=p)[0])
        else:
            index = int(np.argmax(logits))
        if self.trace is not None:
            self.trace.append((kind, x, mask, index))
        return index

    def select_role(self, roles):
        if self.forced_roles:
            return self.forced_roles.pop(0)
        if self.game is None or len(roles) == 1:
            return super().select_role(roles)
        mask = option_mask("role", [r.type.name for r in roles])
        index = self._pick("role", mask)
        return next(r for r in roles if ROLE_INDEX[r.type.name] == index)

    def select_building(self, buildings):
        if self.forced_building is not None or self.game is None or not buildings:
            return super().select_building(buildings)
        mask = option_mask("build", [[b.type.name, p] for b, p in buildings.items()])
        index = self._pick("build", mask)
        if index == N_BUILD - 1:
            return None
        return next(b for b in buildings if BUILD_INDEX[b.type.name] == index)

    def select_plantation(self, plantations):
        if self.game is None or not plantations:
            return super().select_plantation(plantations)
        if len(plantations) == 1:
            return plantations[0]
        mask = option_mask("plant", [p.name for p in plantations])
        index = self._pick("plant", mask)
        return next(p for p in plantations if PLANT_INDEX[p.name] == index)
