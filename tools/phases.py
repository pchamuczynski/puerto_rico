"""What wins in each phase of the game: opening, middle game and final rounds.

    python3 tools/phases.py tools/results/batch*.jsonl > tools/results/phases.md

Phases of a recorded game (the same idea the bots use, ai.strategic_phase):
  opening = rounds 1-4, final = the last 3 rounds of that game, middle = the rest.

For every phase it compares the winners with the other players (roles taken,
buildings bought, money spent, plantations taken, goods sold) and lists the
actions with the highest and lowest win rate when a player did them in that
phase (4-player games: 25% is average). It also shows how the candidate
heuristics versions played each phase differently from v1.
Correlation is not cause: use it to form candidates, then test them.
"""
import collections
import json
import math
import sys

PHASES = ("opening", "middle", "final")
OPENING_ROUNDS, FINAL_ROUNDS = 4, 3
MIN_COUNT = 40  # an action must occur at least this often to be listed


def phase_of(round_number, total_rounds):
    if round_number <= OPENING_ROUNDS:
        return "opening"
    if round_number > total_rounds - FINAL_ROUNDS:
        return "final"
    return "middle"


def load(paths):
    games = []
    for path in paths:
        with open(path) as f:
            games += [json.loads(line) for line in f if line.strip()]
    return games


def rows(games):
    """One row per player and game: win share plus per-phase actions."""
    result = []
    for g in games:
        players = g["players"]
        total = g.get("rounds") or max(r[0] for p in players.values() for r in p.get("roles", [])) or 15
        top = max(p["score"] for p in players.values())
        winners = [n for n, p in players.items() if p["score"] == top]
        for name, p in players.items():
            roles = p.get("roles", [])
            builds = [b for b in p.get("builds", []) if b[1]]
            plants = [x for x in p.get("plants", []) if x[1] and str(x[1]).upper() != "NONE"]
            row = {"win": (1.0 / len(winners)) if name in winners else 0.0,
                   "version": p.get("version", "?"),
                   "seat": p.get("seat"),
                   "score": p["score"],
                   "first_role": roles[0][1].title() if roles else "-",
                   "first_build": builds[0][1].replace("_", " ").title() if builds else "-",
                   "first_build_round": builds[0][0] if builds else 99,
                   "first_plant": plants[0][1].title() if plants else "-",
                   "phase": {ph: collections.Counter() for ph in PHASES}}
            for entry in p.get("roles", []):
                row["phase"][phase_of(entry[0], total)]["role " + entry[1].title()] += 1
            for entry in p.get("builds", []):
                if entry[1]:
                    c = row["phase"][phase_of(entry[0], total)]
                    c["build " + entry[1].replace("_", " ").title()] += 1
                    c["#builds"] += 1
                    c["#spent"] += entry[2] or 0
            for entry in p.get("plants", []):
                if not entry[1] or str(entry[1]).upper() == "NONE":
                    continue
                c = row["phase"][phase_of(entry[0], total)]
                c["plant " + entry[1].title()] += 1
                c["#plants"] += 1
            for entry in p.get("sales", []):
                if not entry[1]:
                    continue
                c = row["phase"][phase_of(entry[0], total)]
                c["sell " + entry[1].title()] += 1
                c["#sales"] += 1
            result.append(row)
    return result


def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else 0.0


def table(header, lines):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(x) for x in line) + " |" for line in lines]
    return "\n".join(out)


def main(paths):
    games = load(paths)
    data = rows(games)
    n_players = round(mean(len(g["players"]) for g in games))
    base = 1.0 / max(1, n_players)
    winners = [r for r in data if r["win"] > 0]
    others = [r for r in data if r["win"] == 0]
    out = [f"# Game phases: {len(games)} games, {len(data)} player results",
           "",
           f"Opening = rounds 1-{OPENING_ROUNDS}, final = the last {FINAL_ROUNDS} rounds of each game, "
           f"middle = the rest. Average game length: {mean(g.get('rounds', 0) for g in games):.1f} rounds. "
           f"Average win rate: {100 * base:.0f}%.",
           "Correlations, not causes: an action that winners take may only be possible because they are ahead.",
           ""]

    # -- volume of activity per phase
    lines = []
    for key, label in (("#builds", "buildings bought"), ("#spent", "doubloons spent on buildings"),
                       ("#plants", "plantations/quarries taken"), ("#sales", "goods sold")):
        line = [label]
        for ph in PHASES:
            line.append(f"{mean(r['phase'][ph][key] for r in winners):.2f} / {mean(r['phase'][ph][key] for r in others):.2f}")
        lines.append(line)
    out += ["## Activity per phase (winners / others, per player)", "",
            table(["", *PHASES], lines), ""]

    # -- roles per phase
    roles = sorted({k for r in data for ph in PHASES for k in r["phase"][ph] if k.startswith("role ")})
    lines = []
    for role in roles:
        line = [role[5:]]
        for ph in PHASES:
            line.append(f"{mean(r['phase'][ph][role] for r in winners):.2f} / {mean(r['phase'][ph][role] for r in others):.2f}")
        lines.append(line)
    out += ["## Roles taken per phase (winners / others, per player)", "",
            table(["role", *PHASES], lines), ""]

    # -- win rate when doing an action in a phase
    for ph in PHASES:
        stats = collections.defaultdict(lambda: [0, 0.0])  # players who did it, wins
        for r in data:
            for key, count in r["phase"][ph].items():
                if count and not key.startswith("#"):
                    stats[key][0] += 1
                    stats[key][1] += r["win"]
        listed = [(key, n, w / n) for key, (n, w) in stats.items() if n >= MIN_COUNT]
        listed.sort(key=lambda x: -x[2])

        def fmt(items):
            return [[key, n, f"{100 * rate:.0f}%", f"{(rate - base) / math.sqrt(base * (1 - base) / n):+.1f}"]
                    for key, n, rate in items]
        out += [f"## {ph.title()}: win rate of players who did it", "",
                f"Best (at least {MIN_COUNT} players; z against the {100 * base:.0f}% average):", "",
                table(["action", "players", "win rate", "z"], fmt(listed[:10])), "",
                "Worst:", "",
                table(["action", "players", "win rate", "z"], fmt(listed[-8:][::-1])), ""]

    # -- how the candidate versions played differently from v1
    versions = sorted({r["version"] for r in data} - {"v1", "?"})
    if versions:
        cand = [r for r in data if r["version"] in versions]
        v1 = [r for r in data if r["version"] == "v1"]
        keys = collections.Counter()
        for r in cand + v1:
            for ph in PHASES:
                for key in r["phase"][ph]:
                    if not key.startswith("#"):
                        keys[(ph, key)] += 1
        diffs = []
        for (ph, key), n in keys.items():
            if n < MIN_COUNT:
                continue
            a = mean(r["phase"][ph][key] for r in cand)
            b = mean(r["phase"][ph][key] for r in v1)
            diffs.append((abs(a - b), ph, key, a, b))
        diffs.sort(reverse=True)
        out += [f"## Candidates ({', '.join(versions)}) vs v1: biggest differences in play", "",
                f"Win rate: candidates {100 * mean(r['win'] for r in cand):.1f}%, v1 {100 * mean(r['win'] for r in v1):.1f}%", "",
                table(["phase", "action", "candidates", "v1"],
                      [[ph, key, f"{a:.2f}", f"{b:.2f}"] for _, ph, key, a, b in diffs[:15]]), ""]
    out += seat_section(data, base)
    print("\n".join(out))


def seat_section(data, base):
    """Does the opening depend on turn order? Seat 1 is governor in round 1."""
    seats = sorted({r["seat"] for r in data if r["seat"] is not None})
    if not seats:
        return []
    out = ["## Turn order (seat 1 is governor in round 1)", "",
           "Start in 4-player games: seats 1-2 begin with an indigo plantation, seats 3-4 with corn; "
           "everybody has 3 doubloons. The governor moves one seat on every round.", ""]
    lines = []
    for seat in seats:
        rs = [r for r in data if r["seat"] == seat]
        lines.append([seat + 1, len(rs), f"{100 * mean(r['win'] for r in rs):.1f}%", f"{mean(r['score'] for r in rs):.1f}",
                      f"{mean(r['first_build_round'] for r in rs if r['first_build_round'] < 99):.1f}"])
    out += [table(["seat", "players", "win rate", "avg VP", "first building in round"], lines), ""]

    for key, label in (("first_role", "Role taken in round 1"), ("first_build", "First building"),
                       ("first_plant", "First plantation taken")):
        options = collections.Counter(r[key] for r in data)
        shown = [o for o, n in options.most_common() if n >= 60][:8]
        lines = []
        for option in shown:
            line = [option]
            for seat in seats:
                rs = [r for r in data if r["seat"] == seat and r[key] == option]
                share = len(rs) / max(1, sum(1 for r in data if r["seat"] == seat))
                line.append(f"{100 * share:.0f}% / {100 * mean(r['win'] for r in rs):.0f}%" if len(rs) >= 15
                            else f"{100 * share:.0f}% / -")
            lines.append(line)
        out += [f"### {label}: how often per seat / win rate when chosen (- = under 15 players)", "",
                table(["choice"] + [f"seat {s + 1}" for s in seats], lines), ""]
    return out


if __name__ == "__main__":
    main(sys.argv[1:])
