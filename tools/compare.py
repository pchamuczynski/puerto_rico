#!/usr/bin/env python3
"""Pooled head-to-head comparison of two heuristics versions.

    python3 tools/compare.py v3 v1 tools/results/batch03.jsonl [more.jsonl ...]

Only games in which both versions played (and nothing else) are used.
Per game it takes the share of the win that went to the candidate's seats
(ties are shared) and the candidate's average score minus the baseline's.
With equal seat counts an even match gives a 50% win share; the verdict
needs the share to be at least two standard errors away from 50%.
"""
import json
import math
import statistics as st
import sys


def compare(candidate, baseline, paths):
    shares, margins = [], []
    for path in paths:
        with open(path) as f:
            for line in f:
                if not line.strip():
                    continue
                game = json.loads(line)
                players = list(game["players"].values())
                versions = {p.get("version") for p in players}
                if versions != {candidate, baseline}:
                    continue
                best = max(p["score"] for p in players)
                winners = [p for p in players if p["score"] == best]
                shares.append(sum(1 for p in winners if p["version"] == candidate) / len(winners))
                mine = [p["score"] for p in players if p["version"] == candidate]
                theirs = [p["score"] for p in players if p["version"] == baseline]
                margins.append(st.mean(mine) - st.mean(theirs))
    return shares, margins


def summary(values):
    mean = st.mean(values)
    error = st.stdev(values) / math.sqrt(len(values)) if len(values) > 1 else float("inf")
    return mean, error


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    candidate, baseline, paths = sys.argv[1], sys.argv[2], sys.argv[3:]
    shares, margins = compare(candidate, baseline, paths)
    if not shares:
        sys.exit(f"no games of {candidate} against {baseline}")
    share, share_error = summary(shares)
    margin, margin_error = summary(margins)
    z = (share - 0.5) / share_error if share_error > 0 else 0.0
    if z >= 2:
        verdict = f"{candidate} is better"
    elif z <= -2:
        verdict = f"{candidate} is worse"
    else:
        verdict = "not clear yet"
    print(f"{candidate} vs {baseline}: {len(shares)} games")
    print(f"  win share of {candidate}: {100 * share:.1f}% +- {100 * share_error:.1f} (even = 50%, z = {z:+.1f})")
    print(f"  score margin per player: {margin:+.2f} +- {margin_error:.2f} VP")
    print(f"  verdict: {verdict}")


if __name__ == "__main__":
    main()
