#!/usr/bin/env python3
"""Compare several heuristics versions that played at the same tables.

    python3 tools/league.py v15 tools/results/batch21.jsonl [more.jsonl ...]

The first argument is the reference (the current champion). For every
version: seats played, win rate (a tie is a shared win; with 4 players 25% is
average), average VP, and - over the games in which the reference also played -
the paired difference to the reference: win rate minus the reference's win rate
and VP minus the reference's VP in the same games, with standard errors and z.
Also the same per phase of the start (indigo or corn seat).
"""
import collections
import json
import math
import statistics as st
import sys


def load(paths):
    games, seen = [], set()
    for path in paths:
        with open(path) as f:
            for line in f:
                if line.strip():
                    game = json.loads(line)
                    key = (game["seed"], tuple(game.get("levels", [])),
                           tuple(sorted(p.get("version", "?") for p in game["players"].values())))
                    if key not in seen:
                        seen.add(key)
                        games.append(game)
    return games


def mean_error(values):
    if not values:
        return float("nan"), float("nan")
    if len(values) == 1:
        return values[0], float("inf")
    return st.mean(values), st.stdev(values) / math.sqrt(len(values))


def start_of(player):
    plantations = player.get("plantations") or []
    return plantations[0].split(".")[-1].upper() if plantations else "?"


def rows(games, start=None):
    """Per version: list of (win, score) and paired differences to each other version."""
    seats = collections.defaultdict(list)
    pairs = collections.defaultdict(list)   # (version, other) -> [(win diff, vp diff)]
    for game in games:
        players = list(game["players"].values())
        best = max(p["score"] for p in players)
        winners = sum(1 for p in players if p["score"] == best)
        by_version = collections.defaultdict(list)
        for p in players:
            if start and start_of(p) != start:
                continue
            win = 1 / winners if p["score"] == best else 0.0
            seats[p.get("version", "?")].append((win, p["score"]))
            by_version[p.get("version", "?")].append((win, p["score"]))
        for a, ra in by_version.items():
            for b, rb in by_version.items():
                if a != b:
                    pairs[a, b].append((st.mean(w for w, _ in ra) - st.mean(w for w, _ in rb),
                                        st.mean(s for _, s in ra) - st.mean(s for _, s in rb)))
    return seats, pairs


def table(reference, games, start=None):
    seats, pairs = rows(games, start)
    out = ["| version | seats | win % | avg VP | games with " + reference + " | win % - " + reference
           + " | z | VP - " + reference + " |", "|---|---|---|---|---|---|---|---|"]
    order = sorted(seats, key=lambda v: -st.mean(w for w, _ in seats[v]))
    for version in order:
        wins = [w for w, _ in seats[version]]
        win, win_error = mean_error(wins)
        vp = st.mean(s for _, s in seats[version])
        if version == reference or not pairs.get((version, reference)):
            out.append(f"| {version} | {len(wins)} | {100 * win:.1f} +-{100 * win_error:.1f} | {vp:.2f} | | | | |")
            continue
        diffs = pairs[version, reference]
        d, d_error = mean_error([x for x, _ in diffs])
        m, m_error = mean_error([y for _, y in diffs])
        z = d / d_error if d_error and d_error > 0 else 0.0
        out.append(f"| {version} | {len(wins)} | {100 * win:.1f} +-{100 * win_error:.1f} | {vp:.2f} | {len(diffs)} "
                   f"| {100 * d:+.1f} +-{100 * d_error:.1f} | {z:+.1f} | {m:+.2f} +-{m_error:.2f} |")
    return "\n".join(out)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    reference, games = sys.argv[1], load(sys.argv[2:])
    print(f"# League: {len(games)} games, reference {reference}\n")
    print(table(reference, games))
    for start in ("INDIGO", "CORN"):
        print(f"\n## Seats that start with {start.lower()}\n")
        print(table(reference, games, start))


if __name__ == "__main__":
    main()
