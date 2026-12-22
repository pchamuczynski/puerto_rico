#!/usr/bin/env python3
"""Summarise self-play results (JSON lines from tools/selfplay.py) as Markdown.

    python3 tools/analyze.py games.jsonl [more.jsonl ...] > summary.md

Win rates count a tie as a shared win. "Owning X -> win rate" is a
correlation, not proof that X causes wins.
"""
import collections
import json
import statistics as st
import sys

LARGE = ("GUILD_HALL", "RESIDENCE", "FORTRESS", "CUSTOMS_HOUSE", "CITY_HALL")


def load(paths):
    games = []
    for path in paths:
        with open(path) as f:
            games += [json.loads(line) for line in f if line.strip()]
    seen, unique = set(), []
    for game in games:  # the same seed may appear twice after re-runs
        key = (game["seed"], tuple(game.get("levels", [])))
        if key not in seen:
            seen.add(key)
            unique.append(game)
    return unique


def player_rows(games):
    rows = []
    for game in games:
        scores = {n: p["score"] for n, p in game["players"].items()}
        best = max(scores.values())
        winners = [n for n in scores if scores[n] == best]
        for name, p in game["players"].items():
            row = dict(p)
            row.setdefault("level", "?")
            row["win"] = 1 / len(winners) if name in winners else 0.0
            row["rounds"] = game["rounds"]
            row["nb"] = len(p["buildings"])
            row["large"] = sum(1 for b in p["buildings"] if b in LARGE)
            row["np"] = sum(1 for x in p["plantations"] if x != "QUARRY")
            row["quarries"] = p["plantations"].count("QUARRY")
            row["ship_share"] = p["export"] / max(1, p["score"])
            rows.append(row)
    return rows


def win_rate(rows):
    return 100 * sum(r["win"] for r in rows) / max(1, len(rows))


def mean(rows, key):
    return st.mean(r[key] for r in rows) if rows else float("nan")


def table(header, lines):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(x) for x in line) + " |" for line in lines]
    return "\n".join(out)


def main(paths):
    games = load(paths)
    if not games:
        print("No games found.")
        return
    rows = player_rows(games)
    players = len(games[0]["players"])
    fair = 100 / players
    winners = [r for r in rows if r["win"] > 0]
    others = [r for r in rows if r["win"] == 0]
    out = []
    out.append(f"# Self-play results: {len(games)} games, {players} players\n")
    out.append(f"- average length: {st.mean(g['rounds'] for g in games):.1f} rounds, "
               f"{st.mean(g['secs'] for g in games):.0f} s per game")
    ends = collections.Counter(g["end"] for g in games)
    out.append("- game ended by: " + ", ".join(f"{k} {v}" for k, v in ends.most_common()))
    out.append(f"- average winning score: {st.mean(max(p['score'] for p in g['players'].values()) for g in games):.1f}")
    out.append(f"- a fair share of wins is {fair:.0f}%\n")

    versions = sorted({r.get("version", "?") for r in rows})
    if len(versions) > 1:
        out.append("## By heuristics version\n")
        out.append(table(["version", "player-games", "win %", "avg score"],
                         [(v, len(rs), f"{win_rate(rs):.1f}", f"{mean(rs, 'score'):.1f}")
                          for v in versions for rs in [[r for r in rows if r.get("version", "?") == v]]]))
        out.append("")

    levels = sorted({r["level"] for r in rows})
    if len(levels) > 1:
        out.append("## By AI level\n")
        out.append(table(["level", "player-games", "win %", "avg score"],
                         [(lv, len(rs), f"{win_rate(rs):.1f}", f"{mean(rs, 'score'):.1f}")
                          for lv in levels for rs in [[r for r in rows if r["level"] == lv]]]))
        out.append("")

    out.append("## By seat (seat 0 is the first governor)\n")
    out.append(table(["seat", "win %", "avg score"],
                     [(s, f"{win_rate(rs):.1f}", f"{mean(rs, 'score'):.1f}")
                      for s in range(players) for rs in [[r for r in rows if r["seat"] == s]]]))

    out.append("\n## Winners vs the rest\n")
    labels = {"score": "final score", "export": "VP from shipping", "building_pts": "VP from buildings",
              "bonus_pts": "large building bonus VP", "money": "doubloons left", "nb": "buildings",
              "large": "large buildings", "np": "plantations", "quarries": "quarries"}
    out.append(table(["", "winners", "others"],
                     [(label, f"{mean(winners, k):.2f}", f"{mean(others, k):.2f}") for k, label in labels.items()]))

    out.append("\n## Strategy by share of score from shipping\n")
    out.append(table(["style", "player-games", "win %", "avg score"],
                     [(name, len(rs), f"{win_rate(rs):.1f}", f"{mean(rs, 'score'):.1f}")
                      for lo, hi, name in [(0, .45, "builder (<45% shipping)"), (.45, .6, "balanced"),
                                           (.6, 1.01, "shipper (>60% shipping)")]
                      for rs in [[r for r in rows if lo <= r["ship_share"] < hi]]]))

    out.append("\n## Large buildings owned\n")
    out.append(table(["large buildings", "player-games", "win %"],
                     [(f"{q}{'+' if q == 3 else ''}", len(rs), f"{win_rate(rs):.1f}")
                      for q in range(4) for rs in [[r for r in rows if min(r['large'], 3) == q]]]))

    out.append("\n## Role choices per game (winners / others)\n")
    roles = sorted({x[1] for r in rows for x in r["roles"]})
    phases = [("rounds 1-5", 1, 5), ("rounds 6-11", 6, 11), ("rounds 12+", 12, 99), ("all", 1, 99)]

    def picks(rs, role, a, b):
        return sum(1 for r in rs for x in r["roles"] if x[1] == role and a <= x[0] <= b) / max(1, len(rs))
    out.append(table(["role"] + [p[0] for p in phases],
                     [[role] + [f"{picks(winners, role, a, b):.2f} / {picks(others, role, a, b):.2f}"
                                for _, a, b in phases] for role in roles]))

    out.append("\n## First role of the game\n")
    first = collections.defaultdict(list)
    for r in rows:
        if r["roles"]:
            first[r["roles"][0][1]].append(r)
    out.append(table(["role", "player-games", "win %"],
                     [(k, len(rs), f"{win_rate(rs):.1f}")
                      for k, rs in sorted(first.items(), key=lambda kv: -win_rate(kv[1]))]))

    out.append("\n## Owning a building\n")
    built_round = collections.defaultdict(list)
    for r in rows:
        for rd, b, _ in r["builds"]:
            if b:
                built_round[b].append(rd)
    lines = []
    for b in {b for r in rows for b in r["buildings"]}:
        have = [r for r in rows if b in r["buildings"]]
        lacking = [r for r in rows if b not in r["buildings"]]
        lines.append((win_rate(have) - win_rate(lacking), b, len(have), win_rate(have), win_rate(lacking),
                      st.mean(built_round[b]) if built_round[b] else 0))
    out.append(table(["building", "owned (player-games)", "win % with", "win % without", "avg round built"],
                     [(b, n, f"{w:.1f}", f"{wo:.1f}", f"{rd:.1f}")
                      for _, b, n, w, wo, rd in sorted(lines, reverse=True)]))

    out.append("\n## First building bought\n")
    first_building = collections.defaultdict(list)
    for r in rows:
        first_building[next((b for _, b, _ in r["builds"] if b), None)].append(r)
    out.append(table(["building", "player-games", "win %"],
                     [(k, len(rs), f"{win_rate(rs):.1f}")
                      for k, rs in sorted(first_building.items(), key=lambda kv: -len(kv[1])) if len(rs) >= 5]))

    out.append("\n## First plantation taken\n")
    first_plantation = collections.defaultdict(list)
    for r in rows:
        if r["plants"]:
            first_plantation[r["plants"][0][1]].append(r)
    out.append(table(["plantation", "player-games", "win %"],
                     [(k, len(rs), f"{win_rate(rs):.1f}")
                      for k, rs in sorted(first_plantation.items(), key=lambda kv: -len(kv[1]))]))
    print("\n".join(out))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
