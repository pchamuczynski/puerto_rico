#!/usr/bin/env python3
"""Play many AI-vs-AI games in parallel and write one JSON line per game.

    python3 tools/selfplay.py --games 100 --levels 5,5,5,5 --out games.jsonl

Levels 4 and 5 use a fixed number of simulations per decision (not a time
budget), so the results do not depend on how fast the machine is.
Seats are rotated by seed when the levels differ. Game i uses seed
--start-seed + i, so runs split over several machines can be merged.
"""
import argparse
import gzip
import json
import os
import random
import sys
import time
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from ai import create_ai, load_heuristics  # noqa: E402
from game import Game  # noqa: E402

# simulations per role choice (normal, endgame) - matches ~3 s / 0.4 s of
# thinking on a typical desktop CPU
SIMULATIONS = {4: (60, 60), 5: (400, 150), 6: (1500, 500)}


def instrument(player, log):
    """Record the decisions of a player (role, building, plantation, sale)."""
    def current_round():
        return player.game.board.city.round if player.game is not None else 0

    select_role, select_building = player.select_role, player.select_building
    select_plantation, select_crop_to_sale = player.select_plantation, player.select_crop_to_sale

    def role(roles):
        coins = {str(r.type): r.coins for r in roles}
        choice = select_role(roles)
        log["roles"].append((current_round(), str(choice.type), coins[str(choice.type)], len(roles)))
        return choice

    def building(buildings):
        choice = select_building(buildings)
        log["builds"].append((current_round(), str(choice.type) if choice else None,
                              buildings.get(choice) if choice else None))
        return choice

    def plantation(plantations):
        choice = select_plantation(plantations)
        log["plants"].append((current_round(), str(getattr(choice, "type", choice))))
        return choice

    def sale(prices):
        choice = select_crop_to_sale(prices)
        log["sales"].append((current_round(), str(choice) if choice is not None else None))
        return choice

    player.select_role, player.select_building = role, building
    player.select_plantation, player.select_crop_to_sale = plantation, sale


def record(player, decisions):
    """Neural-network training data: the board snapshot before every role, building and
    plantation choice, the legal options and the choice (plus the search values of a role)."""
    from nnstate import snapshot
    select_role, select_building, select_plantation = player.select_role, player.select_building, player.select_plantation

    def role(roles):
        state = snapshot(player.game, player.name)
        player.last_search = None
        choice = select_role(roles)
        entry = {"kind": "role", "state": state, "options": [r.type.name for r in roles], "choice": choice.type.name}
        if getattr(player, "last_search", None):
            entry.update(values=player.last_search["values"], visits=player.last_search["visits"])
        decisions.append(entry)
        return choice

    def building(buildings):
        state = snapshot(player.game, player.name)
        choice = select_building(buildings)
        decisions.append({"kind": "build", "state": state,
                          "options": [[b.type.name, price] for b, price in buildings.items()],
                          "choice": choice.type.name if choice is not None else None})
        return choice

    def plantation(plantations):
        state = snapshot(player.game, player.name)
        choice = select_plantation(plantations)
        decisions.append({"kind": "plant", "state": state, "options": [p.name for p in plantations],
                          "choice": choice.name if choice is not None else None})
        return choice

    player.select_role, player.select_building, player.select_plantation = role, building, plantation


def play_one(job):
    seed, levels, heuristics, sim_scale, duplicate, recording = job
    seats = list(zip(levels, heuristics))
    # duplicate deals: each group of len(seats) consecutive seeds gets the same plantation deck,
    # with the versions rotated through all the seats (less luck in the comparison)
    random.seed(seed - seed % len(seats) if duplicate else seed)
    shift = seed % len(seats) if len(set((lv, h["name"]) for lv, h in seats)) > 1 else 0
    seats = seats[shift:] + seats[:shift]
    seat_levels = [lv for lv, _ in seats]
    names = [f"P{i}" for i in range(len(levels))]
    logs = {}
    players = {}
    for i, (name, (level, rules)) in enumerate(zip(names, seats)):
        sims, endgame = SIMULATIONS.get(level, (None, None))
        if sims:
            sims, endgame = max(8, int(sims * sim_scale)), max(8, int(endgame * sim_scale))
        players[name] = create_ai(level, seed=seed * 10 + i, simulations=sims, endgame_simulations=endgame,
                                  heuristics=rules)
        logs[name] = {"roles": [], "builds": [], "plants": [], "sales": []}
        instrument(players[name], logs[name])
        if recording:
            logs[name]["decisions"] = []
            record(players[name], logs[name]["decisions"])

    game = Game(players)
    start = time.time()
    rounds, scores = game.play(verbose=False)
    result = {"seed": seed, "duplicate": duplicate, "levels": seat_levels, "rounds": rounds, "secs": round(time.time() - start, 1),
              "end": game.game_over_condition, "players": {}}
    records = None
    if recording:
        records = {"seed": seed, "final": scores, "rounds": rounds,
                   "players": {name: {"seat": seat, "level": seat_levels[seat], "version": seats[seat][1]["name"],
                                      "decisions": logs[name].pop("decisions")} for seat, name in enumerate(names)}}
    for seat, name in enumerate(names):
        pb = game.board.players[name]
        building_points = sum(b.points for b in pb.buildings)
        result["players"][name] = {
            "seat": seat, "level": seat_levels[seat], "version": seats[seat][1]["name"], "score": scores[name],
            "export": pb.export_points, "building_pts": building_points,
            "bonus_pts": scores[name] - building_points - pb.export_points,
            "money": pb.money, "workers_total": pb.workers,
            "buildings": [str(b.type) for b in pb.buildings],
            "plantations": [str(p.type) for p in pb.plantations],
            **logs[name]}
    return result, records


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--games", type=int, default=10)
    parser.add_argument("--start-seed", type=int, default=0)
    parser.add_argument("--levels", default="5,5,5,5", help="comma separated AI levels, one per seat (3-5 seats)")
    parser.add_argument("--heuristics", default="",
                        help="comma separated heuristics files, one per seat or one for all "
                             "(default: heuristics.json)")
    parser.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 1) - 2),
                        help="parallel games (default: all cores but two)")
    parser.add_argument("--sim-scale", type=float, default=1.0,
                        help="multiply the simulations of levels 4-5 (e.g. 0.1 for a quick test)")
    parser.add_argument("--duplicate", action="store_true",
                        help="duplicate deals: every group of N consecutive seeds (N = seats) shares a deck")
    parser.add_argument("--out", default="games.jsonl")
    parser.add_argument("--record", default="",
                        help="also write the decisions with board snapshots (neural-network training data) "
                             "to this .jsonl.gz file")
    args = parser.parse_args()

    levels = [int(x) for x in args.levels.split(",")]
    if not 3 <= len(levels) <= 5:
        parser.error("3 to 5 levels are needed")
    files = [f for f in args.heuristics.split(",") if f] or [None]
    if len(files) == 1:
        files *= len(levels)
    if len(files) != len(levels):
        parser.error("give one heuristics file, or one per seat")
    heuristics = [load_heuristics(f) for f in files]
    jobs = [(seed, levels, heuristics, args.sim_scale, args.duplicate, bool(args.record))
            for seed in range(args.start_seed, args.start_seed + args.games)]
    start = time.time()
    recorder = gzip.open(args.record, "at") if args.record else None
    with Pool(args.workers) as pool, open(args.out, "a") as out:
        for done, (result, records) in enumerate(pool.imap_unordered(play_one, jobs), start=1):
            out.write(json.dumps(result) + "\n")
            out.flush()
            if recorder is not None:
                recorder.write(json.dumps(records, separators=(",", ":")) + "\n")
                recorder.flush()
            scores = " ".join(f"{p['score']}" for p in result["players"].values())
            print(f"[{done}/{len(jobs)}] seed {result['seed']}: {result['rounds']} rounds, "
                  f"{result['secs']:.0f}s, scores {scores}", flush=True)
    if recorder is not None:
        recorder.close()
    print(f"{len(jobs)} games in {time.time() - start:.0f}s -> {args.out}")


if __name__ == "__main__":
    main()
