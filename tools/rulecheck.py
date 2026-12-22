#!/usr/bin/env python3
"""Does the bot follow its rules? Compare every rule of a heuristics file
with what the bot actually did, against a baseline that played in the same games.

    python3 tools/rulecheck.py tools/heuristics/v15.json v1 tools/results/batch16.jsonl ...

For every entry that differs from the baseline in a phase (a building, plantation
or role bias; quarry / large-building / trading / shipping / production weight)
it counts the matching action per player in that phase (e.g. "build Guild Hall
in the middle game") for the candidate and for the baseline, and checks whether
the difference goes the way the rule says:

    followed   the difference has the rule's direction (z >= 2)
    weak       right direction, but not clear yet (0 < z < 2)
    ignored    no difference or the wrong direction
    rare       the action (almost) never happens for either version, so the
               rule cannot change much - usually a "never build X" rule that
               the bot already obeyed without it
    dropped    a rule of the baseline that the candidate does not have (no rule to follow)
    indirect   money_weight: no single action shows it (shown for information)

by_start rules are checked on the players with that start (indigo / corn seat).
The phases are the ones of the candidate (opening_rounds, final_rounds); the
final rounds are counted back from the real end of each game.
"""
import collections
import json
import math
import os
import statistics as st
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ai import (FINAL_ROUNDS, OPENING_ROUNDS, TABLES, load_heuristics, phase_value,  # noqa: E402
                start_profile)

PHASES = ("opening", "middle", "final")
LARGE = {"GUILD_HALL", "RESIDENCE", "FORTRESS", "CUSTOMS_HOUSE", "CITY_HALL"}
PRODUCTION = {"SMALL_INDIGO_PLANT", "LARGE_INDIGO_PLANT", "SMALL_SUGAR_MILL", "LARGE_SUGAR_MILL",
              "TOBACCO_STORAGE", "COFFEE_ROASTER"}
# weight -> (description, function(player log, phase test) -> count)
WEIGHTS = {
    "quarry_weight": ("take a quarry", lambda p, f: sum(1 for r, t in p["plants"] if t == "QUARRY" and f(r))),
    "large_building_weight": ("build a large building",
                              lambda p, f: sum(1 for r, b, _ in p["builds"] if b in LARGE and f(r))),
    "production_weight": ("build a production building",
                          lambda p, f: sum(1 for r, b, _ in p["builds"] if b in PRODUCTION and f(r))),
    "trading_weight": ("take Trader", lambda p, f: sum(1 for r, x, *_ in p["roles"] if x == "TRADER" and f(r))),
    "shipping_weight": ("take Captain", lambda p, f: sum(1 for r, x, *_ in p["roles"] if x == "CAPTAIN" and f(r))),
    "money_weight": ("doubloons spent on buildings (saving makes big buys possible: no clear direction)",
                     lambda p, f: -sum(c or 0 for r, b, c in p["builds"] if b and f(r))),
}
ACTION = {"building_bias": "build", "plantation_bias": "plant", "role_bias": "take"}


def counter(table, key):
    if table == "building_bias":
        return lambda p, f: sum(1 for r, b, _ in p["builds"] if b == key and f(r))
    if table == "plantation_bias":
        return lambda p, f: sum(1 for r, t in p["plants"] if t == key and f(r))
    return lambda p, f: sum(1 for r, x, *_ in p["roles"] if x == key and f(r))


def phase_test(phase, rounds, profile):
    opening = profile.get("opening_rounds", OPENING_ROUNDS)
    final = profile.get("final_rounds", FINAL_ROUNDS)
    if phase == "opening":
        return lambda r: r <= opening
    if phase == "final":
        return lambda r: r > opening and r > rounds - final
    return lambda r: opening < r <= rounds - final


def start_of(player):
    return (player.get("plantations") or ["?"])[0]


def rules(candidate, baseline, start):
    """(table or weight, key, phase, candidate value, baseline value) that differ."""
    cand, base = start_profile(candidate, start), start_profile(baseline, start)
    out = []
    for name in WEIGHTS:
        for phase in PHASES:
            a, b = phase_value(cand.get(name, 1.0), phase, 1.0), phase_value(base.get(name, 1.0), phase, 1.0)
            if abs(a - b) > 1e-9:
                out.append((name, None, phase, a, b))
    for table in TABLES:
        for key in sorted(set(cand.get(table, {})) | set(base.get(table, {}))):
            for phase in PHASES:
                a = phase_value(cand.get(table, {}).get(key, 0.0), phase, 0.0)
                b = phase_value(base.get(table, {}).get(key, 0.0), phase, 0.0)
                searched = (table == "role_bias" and abs(a) > 1e-9 and
                            phase_value(cand.get("search_role_weight", 0.0), phase, 0.0)
                            != phase_value(base.get("search_role_weight", 0.0), phase, 0.0))
                if abs(a - b) > 1e-9:
                    out.append((table, key, phase, a, b))
                elif searched:  # same bias, but now it also counts in the searched role choice
                    out.append((table, key, phase, a, 0.0))
    return out


def check(candidate, baseline_name, games, start=None):
    baseline = {"name": baseline_name}
    for path in ("tools/heuristics/%s.json" % baseline_name,):
        if os.path.exists(path):
            baseline = load_heuristics(path)
    rows = []
    for table, key, phase, a, b in rules(candidate, baseline, start):
        count = WEIGHTS[table][1] if table in WEIGHTS else counter(table, key)
        values = {candidate["name"]: [], baseline_name: []}
        for game in games:
            for p in game["players"].values():
                if p.get("version") in values and (start is None or start_of(p) == start):
                    profile = start_profile(candidate, start_of(p))
                    values[p["version"]].append(count(p, phase_test(phase, game["rounds"], profile)))
        x, y = values[candidate["name"]], values[baseline_name]
        if len(x) < 2 or len(y) < 2:
            continue
        mx, my = st.mean(x), st.mean(y)
        se = math.sqrt(st.variance(x) / len(x) + st.variance(y) / len(y))
        direction = 1 if a > b else -1
        if se > 0:
            z = direction * (mx - my) / se
        else:  # no spread at all: every player did the same
            z = 0.0 if mx == my else math.copysign(99.0, direction * (mx - my))
        if table == "money_weight":
            mx, my = -mx, -my
        neutral = 1.0 if table in WEIGHTS else 0.0
        if abs(a - neutral) < 1e-9:
            verdict = "dropped"   # the baseline's rule is not in the candidate
        elif table == "money_weight":
            verdict = "indirect"
        elif max(abs(mx), abs(my)) < 0.02:
            verdict = "rare"
        elif z >= 2:
            verdict = "followed"
        elif z > 0:
            verdict = "weak"
        else:
            verdict = "ignored"
        what = WEIGHTS[table][0] if table in WEIGHTS else f"{ACTION[table]} {key.replace('_', ' ').title()}"
        rule = f"{table.replace('_', ' ')} {b:g} -> {a:g}" if table in WEIGHTS else f"bias {a - b:+g}"
        rows.append((phase, what, rule, mx, my, z, verdict))
    return rows


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    candidate, baseline, paths = load_heuristics(sys.argv[1]), sys.argv[2], sys.argv[3:]
    games = [json.loads(line) for path in paths for line in open(path) if line.strip()]
    name = candidate["name"]
    games = [g for g in games if name in {p.get("version") for p in g["players"].values()}
             and baseline in {p.get("version") for p in g["players"].values()}]
    print(f"# Rule check: {name} against {baseline}, {len(games)} games\n")
    print("Count per player in the phase; z > 0 means the rule's direction.\n")
    groups = [(None, "All seats")]
    if "by_start" in candidate:
        groups += [(s, f"Seats that start with {s.lower()} (by_start rules included)") for s in candidate["by_start"]]
    totals = collections.Counter()
    for start, title in groups:
        rows = check(candidate, baseline, games, start)
        print(f"## {title}\n")
        print(f"| phase | action | rule | {name} | {baseline} | z | verdict |")
        print("|---|---|---|---|---|---|---|")
        for phase, what, rule, mx, my, z, verdict in sorted(rows, key=lambda r: (PHASES.index(r[0]), -r[5])):
            print(f"| {phase} | {what} | {rule} | {mx:.2f} | {my:.2f} | {z:+.1f} | **{verdict}** |")
            totals[verdict] += 1
        print()
    print("Summary (all groups): " + ", ".join(f"{v} {totals[v]}" for v in ("followed", "weak", "ignored", "rare", "indirect", "dropped")))


if __name__ == "__main__":
    main()
