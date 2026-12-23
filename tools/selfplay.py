#!/usr/bin/env python3
"""Play many AI-vs-AI games in parallel and write one JSON line per game.

    python3 tools/selfplay.py --games 100 --levels 5,5,5,5 --out games.jsonl

Levels 4 and 5 use a fixed number of simulations per decision (not a time
budget), so the results do not depend on how fast the machine is.
Seats are rotated by seed when the levels differ. Game i uses seed
--start-seed + i, so runs split over several machines can be merged.
"""
import argparse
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


def play_one(job):
    seed, levels, heuristics, sim_scale, duplicate = job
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

    game = Game(players)
    start = time.time()
    rounds, scores = game.play(verbose=False)
    result = {"seed": seed, "duplicate": duplicate, "levels": seat_levels, "rounds": rounds, "secs": round(time.time() - start, 1),
              "end": game.game_over_condition, "players": {}}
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
    return result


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
    jobs = [(seed, levels, heuristics, args.sim_scale, args.duplicate)
            for seed in range(args.start_seed, args.start_seed + args.games)]
    start = time.time()
    with Pool(args.workers) as pool, open(args.out, "a") as out:
        for done, result in enumerate(pool.imap_unordered(play_one, jobs), start=1):
            out.write(json.dumps(result) + "\n")
            out.flush()
            scores = " ".join(f"{p['score']}" for p in result["players"].values())
            print(f"[{done}/{len(jobs)}] seed {result['seed']}: {result['rounds']} rounds, "
                  f"{result['secs']:.0f}s, scores {scores}", flush=True)
    print(f"{len(jobs)} games in {time.time() - start:.0f}s -> {args.out}")


if __name__ == "__main__":
    main()
