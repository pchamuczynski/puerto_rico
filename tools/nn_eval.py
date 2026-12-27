#!/usr/bin/env python3
"""Strength of neural-network models: each plays one seat (rotated) against 3 copies of a benchmark level.

    .venv/bin/python tools/nn_eval.py nn_model.npz --levels 3,4 --games 240
"""
import os
# one math thread per process: the parallel games already use the cores we allow
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, "1")
import argparse, math, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nn_selfplay  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("models", nargs="+")
    ap.add_argument("--levels", default="3,4")
    ap.add_argument("--games", type=int, default=240)
    ap.add_argument("--seed", type=int, default=700000)
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 1) - 2))
    args = ap.parse_args()
    with Pool(args.workers) as pool:
        for model in args.models:
            for level in [int(x) for x in args.levels.split(",")]:
                share, margin = nn_selfplay.evaluate(pool, os.path.abspath(model), ("level", level), args.games, args.seed + 1000 * level)
                z = (share - 0.25) / math.sqrt(0.25 * 0.75 / args.games)
                print(f"{model} vs 3x level {level}: win share {100 * share:.1f}% (z {z:+.1f}), {margin:+.2f} VP vs their average", flush=True)


if __name__ == "__main__":
    main()
