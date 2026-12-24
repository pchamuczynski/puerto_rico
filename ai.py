"""Computer opponents for Puerto Rico, with five difficulty levels.

    Level 1  Novice   - mostly random moves with a little common sense
    Level 2  Casual   - plays reasonable moves but blunders often
    Level 3  Skilled  - consistent heuristic strategy, never random
    Level 4  Expert   - searches every role choice by simulating the rest of
                        the round against the other players' likely replies
    Level 5  Master   - Monte Carlo search over role choices: hundreds of
                        simulated two-round futures per move (played out to the
                        end of the game once it is close), chosen by UCB1, hidden
                        information (plantation deck order) re-shuffled in every
                        simulation so it never "cheats"

Usage:
    from ai import create_ai
    players = {"Me": HumanPlayer("Me"), "Bot": create_ai(5)}

All AI players implement the same callback interface as RandomPlayer /
HumanPlayer.  They additionally receive read access to the (public) game state
through `attach(game, name)`, which Game.play() calls automatically.
"""
import copy
import json
import math
import os
import random
import time

from board import Role, Building, Plantation, Crop
from player import AbstractPlayer

RT = Role.RoleType
BT = Building.BuildingType
PT = Plantation.PlantationType
CT = Crop.CropType

PLANTATION_CROP = {
    PT.CORN: CT.CORN,
    PT.INDIGO: CT.INDIGO,
    PT.SUGAR: CT.SUGAR,
    PT.TOBACCO: CT.TOBACCO,
    PT.COFFEE: CT.COFFEE,
}
CROP_PLANTATION = {crop: plantation for plantation, crop in PLANTATION_CROP.items()}

PRODUCTION_BUILDINGS = {
    BT.SMALL_INDIGO_PLANT: CT.INDIGO,
    BT.LARGE_INDIGO_PLANT: CT.INDIGO,
    BT.SMALL_SUGAR_MILL: CT.SUGAR,
    BT.LARGE_SUGAR_MILL: CT.SUGAR,
    BT.TOBACCO_STORAGE: CT.TOBACCO,
    BT.COFFEE_ROASTER: CT.COFFEE,
}
SMALL_PRODUCTION = {BT.SMALL_INDIGO_PLANT, BT.SMALL_SUGAR_MILL}
LARGE_BUILDINGS = {BT.GUILD_HALL, BT.RESIDENCE, BT.FORTRESS, BT.CUSTOMS_HOUSE, BT.CITY_HALL}
FACTORY_MONEY = [0, 0, 1, 2, 3, 5]

# Expected number of craftsman phases per round that turn into goods.
CRAFT_RATE = 0.65


# ---------------------------------------------------------------------------
# Static evaluation helpers
# ---------------------------------------------------------------------------

def plantation_counts(pb):
    counts = {t: 0 for t in PT}
    for plantation in pb.plantations:
        counts[plantation.type] += 1
    return counts


def building_capacity(pb):
    capacity = {c: 0 for c in CT}
    for building in pb.buildings:
        crop = PRODUCTION_BUILDINGS.get(building.type)
        if crop is not None:
            capacity[crop] += building.max_workers
    return capacity


def full_production(pb, counts=None, capacity=None):
    """Production if every plantation and building were staffed."""
    counts = counts or plantation_counts(pb)
    capacity = capacity or building_capacity(pb)
    result = {CT.CORN: counts[PT.CORN]}
    for crop in (CT.INDIGO, CT.SUGAR, CT.TOBACCO, CT.COFFEE):
        result[crop] = min(counts[CROP_PLANTATION[crop]], capacity[crop])
    return result


def remaining_rounds(game):
    """Rough estimate of how many rounds the game still lasts."""
    if game.game_over:
        return 0.0
    city = game.board.city
    boards = list(game.board.players.values())
    n = len(boards)
    production = sum(sum(pb.production_potential().values()) for pb in boards)
    by_points = city.available_points / max(2.5, 0.7 * production)
    empty = sum(pb.empty_building_worker_spaces() for pb in boards)
    by_workers = city.total_workers / (0.85 * max(n, empty))
    by_buildings = min(pb.free_building_spaces() for pb in boards) / 0.8
    return max(0.5, min(by_points, by_workers, by_buildings, 16.0))


def money_value(rounds_left):
    """VP-equivalent of one doubloon; money is worthless once the game ends."""
    return 0.06 + 0.44 * min(1.0, rounds_left / 8.0)


def good_value(pb, crop, mv):
    """Expected VP-equivalent of holding one good (ship it or sell it)."""
    harbor = 0.3 if pb.active(BT.HARBOR) else 0.0
    market = (0.5 if pb.active(BT.SMALL_MARKET) else 0.0) + (1.0 if pb.active(BT.LARGE_MARKET) else 0.0)
    return 0.75 + harbor + 0.5 * (int(crop) + market) * mv


def building_round_utility(pb, btype, mv, production_total, crop_types):
    """VP-equivalent per round of an occupied non-production building."""
    plantations = len(pb.plantations)
    if btype == BT.HARBOR:
        return 0.45 if production_total > 0 else 0.1
    if btype == BT.WHARF:
        return 0.15 * min(production_total, 6)
    if btype == BT.FACTORY:
        return CRAFT_RATE * FACTORY_MONEY[min(crop_types, 5)] * mv
    if btype == BT.SMALL_MARKET:
        return 0.6 * mv
    if btype == BT.LARGE_MARKET:
        return 1.2 * mv
    if btype == BT.OFFICE:
        return 0.35 * mv
    if btype == BT.HACIENDA:
        return 0.2 if plantations < 11 else 0.0
    if btype == BT.CONSTRUCTION_HUT:
        return 0.12 if plantations < 12 else 0.0
    if btype == BT.SMALL_WAREHOUSE:
        return min(0.3, 0.1 * crop_types)
    if btype == BT.LARGE_WAREHOUSE:
        return min(0.5, 0.15 * crop_types)
    if btype == BT.HOSPICE:
        return 0.15 if plantations < 12 else 0.0
    if btype == BT.UNIVERSITY:
        return 0.2
    return 0.02  # large buildings: their bonus is already in score()


def large_bonus_now(pb, building):
    """End-game bonus a large building would give right now if it is manned."""
    saved = pb.buildings[building]
    pb.buildings[building] = 1
    manned = pb.score()
    pb.buildings[building] = 0
    empty = pb.score()
    pb.buildings[building] = saved
    return manned - empty


def evaluate(game, name, rounds_left=None, mv=None, weights=None):
    """Estimated final victory points of a player. weights (from the heuristics'
    eval_weight) scale the parts of the estimate: money, goods, stream, buildings, quarries."""
    w = weights or {}
    if rounds_left is None:
        rounds_left = remaining_rounds(game)
        mv = money_value(rounds_left)
    pb = game.board.players[name]
    value = pb.score() + pb.money * mv * w.get("money", 1.0)
    if rounds_left <= 0:
        return value

    for crop, amount in pb.crops.items():
        value += amount * good_value(pb, crop, mv) * 0.7 * w.get("goods", 1.0)

    counts = plantation_counts(pb)
    capacity = building_capacity(pb)
    active = pb.production_potential()
    full = full_production(pb, counts, capacity)
    stream = 0.0
    production_total = 0.0
    crop_types = 0
    for crop in CT:
        rate = active[crop] + 0.55 * (full[crop] - active[crop])
        rate = min(rate, 5.0) + 0.3 * max(0.0, rate - 5.0)
        stream += rate * good_value(pb, crop, mv)
        production_total += rate
        if rate >= 0.5:
            crop_types += 1
    value += rounds_left * CRAFT_RATE * stream * w.get("stream", 1.0)

    for building, workers in pb.buildings.items():
        if building.type in PRODUCTION_BUILDINGS:
            continue
        staffed = 1.0 if workers > 0 else 0.5
        value += (rounds_left * staffed * building_round_utility(pb, building.type, mv, production_total, crop_types)
                  * w.get("buildings", 1.0))

    quarries = counts[PT.QUARRY]
    active_quarries = min(pb.active_quarries(), 4)
    value += (rounds_left * 0.6 * mv * (active_quarries + 0.5 * max(0, min(quarries, 4) - active_quarries))
              * w.get("quarries", 1.0))
    value += 0.15 * max(0, pb.unemployed_workers())
    return value


def relative_value(game, name, weights=None):
    """How far ahead of the opponents a player is (what the search maximises).
    weights["leader"]: how much the strongest opponent counts against the average one (0.5)."""
    rounds_left = remaining_rounds(game)
    mv = money_value(rounds_left)
    mine = evaluate(game, name, rounds_left, mv, weights)
    others = [evaluate(game, other, rounds_left, mv, weights) for other in game.board.players if other != name]
    leader = (weights or {}).get("leader", 0.5)
    result = mine - leader * max(others) - (1.0 - leader) * sum(others) / len(others)
    if game.game_over:
        result += 3.0 if mine > max(others) else (-3.0 if mine < max(others) else 0.0)
    return result


def order_from(game, name):
    order = game.turn_order
    index = order.index(name)
    return order[index:] + order[:index]


# ---------------------------------------------------------------------------
# Heuristic player (levels 1-3, and the rollout policy for levels 4-5)
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Tunable strategy ("heuristics"). Every value is neutral by default; a
# heuristics file (JSON) overrides some of them. Biases are in victory
# points; weights multiply a part of the evaluation.

NEUTRAL_HEURISTICS = {
    "name": "neutral",
    "building_bias": {},        # {"GUILD_HALL": 2.0, "HACIENDA": -1.5, ...}
    "plantation_bias": {},      # {"CORN": 0.5, "QUARRY": 1.0, ...}
    "role_bias": {},            # {"TRADER": {"early": 0, "mid": 0.5, "late": 0.5}, ...}
    "large_building_weight": 1.0,   # value of the end-game bonus of large buildings
    "quarry_weight": 1.0,           # value of quarries
    "shipping_weight": 1.0,         # value of the captain phase
    "trading_weight": 1.0,          # value of the trader phase
    "money_weight": 1.0,            # value of doubloons
    "production_weight": 1.0,       # value of the future production of a production building
    "search_role_weight": 0.0,      # levels 4-6: how much role_bias counts in the searched role choice
    "search_builds": 0,             # levels 4-6: compare the N best buildings (and none) by simulation
    "build_search_share": 0.3,      # ... with this share of the role-choice budget
    "exploration_scale": 1.0,       # levels 4-6: multiplies the UCB exploration of the search
    "rollout_epsilon": 0.0,         # levels 4-6: chance of a random move in the simulated games
                                    # ("rollout_epsilon_self": a different chance for the bot's own moves)
    "eval_weight": {},              # levels 4-6: scale parts of the position estimate the search uses
                                    # (money, goods, stream, buildings, quarries; leader = weight of the best opponent, 0.5)
    # Optional: "opening_rounds" (default 4) and "final_rounds" (default 3.0) move the
    # phase borders; "by_start": {"INDIGO": {...}, "CORN": {...}} overrides any entry
    # for players who started with that plantation (i.e. by seat).
}

HEURISTICS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "heuristics.json")


def load_heuristics(path=None):
    """Read a heuristics file; missing values stay neutral. With no path,
    use heuristics.json next to this file (the strategy of the shipped bots)."""
    path = path or HEURISTICS_FILE
    result = copy.deepcopy(NEUTRAL_HEURISTICS)
    if os.path.exists(path):
        with open(path) as f:
            result.update(json.load(f))
    return result


def game_phase(game):
    """Fixed-round phases, kept for the role_bias tables of older heuristics files."""
    round_number = getattr(game.board.city, "round", 1) if game is not None else 1
    return "early" if round_number <= 5 else ("mid" if round_number <= 11 else "late")


OPENING_ROUNDS = 4      # rounds 1-4 are the opening
FINAL_ROUNDS = 3.0      # the final rounds: the game is expected to end within 3 rounds
PHASE_ALIASES = {"opening": "early", "middle": "mid", "final": "late"}


def strategic_phase(round_number, rounds_left):
    """opening, middle or final: the final rounds are measured from the
    estimated end of the game, not from a fixed round number."""
    if round_number <= OPENING_ROUNDS:
        return "opening"
    if rounds_left <= FINAL_ROUNDS:
        return "final"
    return "middle"


TABLES = ("building_bias", "plantation_bias", "role_bias")
_PROFILES = {}


def start_profile(heuristics, start):
    """The heuristics of a player whose first plantation is `start` (e.g. "INDIGO"):
    the entries of heuristics["by_start"][start] override the general ones
    (bias tables are merged entry by entry). Cached, as rollouts ask often."""
    key = (id(heuristics), start)
    cached = _PROFILES.get(key)
    if cached is not None and cached[0] is heuristics:
        return cached[1]
    override = heuristics.get("by_start", {}).get(start) if start else None
    if not override:
        profile = heuristics
    else:
        profile = dict(heuristics)
        for name, value in override.items():
            if name in TABLES:
                profile[name] = {**heuristics.get(name, {}), **value}
            else:
                profile[name] = value
    _PROFILES[key] = (heuristics, profile)
    return profile


def phase_value(value, phase, default):
    """A heuristics entry is a number, or {"opening": x, "middle": y, "final": z}
    (early/mid/late accepted too); missing phases fall back to the default."""
    if isinstance(value, dict):
        if phase in value:
            return value[phase]
        return value.get(PHASE_ALIASES.get(phase, phase), default)
    return value


class HeuristicAI(AbstractPlayer):
    def __init__(self, epsilon=0.0, rng=None, label="Heuristic AI", heuristics=None):
        # note: self.board is set by Game.play() through AbstractPlayer.board()
        self.game = None
        self.name = None
        self.epsilon = epsilon
        self.rng = rng or random.Random()
        self.forced_roles = []
        self.forced_building = None   # (type or None,) : the next select_building must take it (simulations)
        self.label = label
        self.heuristics = heuristics if heuristics is not None else NEUTRAL_HEURISTICS

    def attach(self, game, name):
        self.game = game
        self.name = name

    # -- helpers -----------------------------------------------------------

    def _explore(self):
        return self.epsilon > 0 and self.rng.random() < self.epsilon

    def _me(self):
        return self.game.board.players[self.name] if self.game else self.board

    def _profile(self):
        """The heuristics for this player: by_start overrides for its starting plantation."""
        if "by_start" not in self.heuristics:
            return self.heuristics
        try:
            start = self._me().plantations[0].type.name
        except (AttributeError, IndexError):
            start = None
        return start_profile(self.heuristics, start)

    def _phase(self, rounds_left):
        round_number = getattr(self.game.board.city, "round", 1) if self.game is not None else 1
        profile = self._profile()
        if "opening_rounds" in profile or "final_rounds" in profile:
            if round_number <= profile.get("opening_rounds", OPENING_ROUNDS):
                return "opening"
            return "final" if rounds_left <= profile.get("final_rounds", FINAL_ROUNDS) else "middle"
        return strategic_phase(round_number, rounds_left)

    def _weight(self, name, rounds_left):
        """A *_weight entry of the heuristics, for the current phase."""
        return phase_value(self._profile().get(name, 1.0), self._phase(rounds_left), 1.0)

    def _bias(self, table, key, rounds_left):
        """A building_bias / plantation_bias / role_bias entry, for the current phase."""
        value = self._profile().get(table, {}).get(key, 0.0)
        if table == "role_bias" and isinstance(value, dict) and not any(k in value for k in PHASE_ALIASES):
            # old files: early/mid/late by fixed rounds
            return value.get(game_phase(self.game), 0.0)
        return phase_value(value, self._phase(rounds_left), 0.0)

    def _context(self):
        if self.game is None:
            return 8.0, money_value(8.0)
        rounds_left = remaining_rounds(self.game)
        return rounds_left, money_value(rounds_left) * self._weight("money_weight", rounds_left)

    def plantation_value(self, pb, ptype, rounds_left, mv):
        if len(pb.plantations) >= 12:
            return 0.0
        counts = plantation_counts(pb)
        staff = 0.6
        if ptype == PT.QUARRY:
            quarries = counts[PT.QUARRY]
            if quarries >= 4:
                return 0.1
            return (rounds_left * 0.7 * mv * staff * (1.0 - 0.15 * quarries) * self._weight("quarry_weight", rounds_left)
                    + self._bias("plantation_bias", "QUARRY", rounds_left))
        crop = PLANTATION_CROP[ptype]
        if crop == CT.CORN:
            unit = 1.0
        else:
            unit = 1.0 if building_capacity(pb)[crop] > counts[ptype] else 0.35
        if counts[ptype] >= 4:
            unit *= 0.6
        diversity = 0.5 if counts[ptype] == 0 else 0.0
        return (rounds_left * CRAFT_RATE * good_value(pb, crop, mv) * unit * staff + diversity
                + self._bias("plantation_bias", ptype.name, rounds_left))

    def large_bonus_estimate(self, pb, btype, rounds_left):
        if btype == BT.GUILD_HALL:
            small = sum(1 for b in pb.buildings if b.type in SMALL_PRODUCTION)
            large = sum(1 for b in pb.buildings if b.type in PRODUCTION_BUILDINGS and b.type not in SMALL_PRODUCTION)
            return small + 2 * large + 0.15 * rounds_left
        if btype == BT.RESIDENCE:
            projected = min(12, len(pb.plantations) + int(rounds_left * 0.5))
            return {10: 5, 11: 6, 12: 7}.get(projected, 4)
        if btype == BT.FORTRESS:
            return (pb.workers + rounds_left * 0.9) / 3.0
        if btype == BT.CUSTOMS_HOUSE:
            return (pb.export_points + rounds_left * 1.2) / 4.0
        if btype == BT.CITY_HALL:
            violet = sum(1 for b in pb.buildings if b.type not in PRODUCTION_BUILDINGS)
            return violet + 1 + 0.2 * rounds_left
        return 0.0

    def building_value(self, pb, building, rounds_left, mv):
        btype = building.type
        value = float(building.points)
        staff = 0.8
        if btype in PRODUCTION_BUILDINGS:
            crop = PRODUCTION_BUILDINGS[btype]
            counts = plantation_counts(pb)
            capacity = building_capacity(pb)
            plantations = counts[CROP_PLANTATION[crop]]
            useful = min(building.max_workers, max(0, plantations - capacity[crop]))
            potential = min(building.max_workers, max(0, plantations + 2 - capacity[crop])) - useful
            production = rounds_left * CRAFT_RATE * good_value(pb, crop, mv) * (useful + 0.35 * potential) * staff
            if useful > 0 and capacity[crop] == 0:
                production += 0.5 + (0.6 * rounds_left * mv if pb.active(BT.FACTORY) else 0.0)
            value += production * self._weight("production_weight", rounds_left)
        elif btype in LARGE_BUILDINGS:
            value += self.large_bonus_estimate(pb, btype, rounds_left) * self._weight("large_building_weight", rounds_left)
        else:
            full = full_production(pb)
            production_total = sum(full.values())
            crop_types = sum(1 for amount in full.values() if amount > 0)
            if btype == BT.FACTORY:
                crop_types = max(crop_types, 1)
            value += rounds_left * staff * building_round_utility(pb, btype, mv, production_total, crop_types)
        return value + self._bias("building_bias", btype.name, rounds_left)

    def build_options(self, pb, discount):
        city = self.game.board.city
        quarries = pb.active_quarries()
        owned = {b.type for b in pb.buildings}
        options = {}
        for building, count in city.available_buildings.items():
            if count <= 0 or building.type in owned:
                continue
            if building.spaces_occupied > pb.free_building_spaces():
                continue
            price = building.cost - min(quarries, building.max_discount) - discount
            if price <= pb.money:
                options[building] = price
        return options

    # -- worker placement (bounded knapsack over production chains) ---------

    def worker_items(self, pb, mv):
        counts = plantation_counts(pb)
        capacity = building_capacity(pb)
        items = []  # (weight, value, kind, payload)
        for crop in CT:
            gv = good_value(pb, crop, mv)
            ptype = CROP_PLANTATION[crop]
            units = counts[ptype] if crop == CT.CORN else min(counts[ptype], capacity[crop])
            for k in range(units):
                value = CRAFT_RATE * gv * (0.9 ** k) + (0.15 if k == 0 and crop != CT.CORN else 0.0)
                items.append((1, value, "plantation", ptype) if crop == CT.CORN else (2, value, "pair", crop))
        for k in range(counts[PT.QUARRY]):
            items.append((1, 0.6 * mv if k < 4 else 0.01, "plantation", PT.QUARRY))
        full = full_production(pb, counts, capacity)
        production_total = sum(full.values())
        crop_types = sum(1 for amount in full.values() if amount > 0)
        rounds_left = remaining_rounds(self.game) if self.game is not None else 6
        for building in pb.buildings:
            if building.type in PRODUCTION_BUILDINGS:
                continue
            value = building_round_utility(pb, building.type, mv, production_total, crop_types)
            if building.type in LARGE_BUILDINGS:
                # the end-game bonus only counts with a colonist on the building;
                # what matters is being manned when the game ends
                bonus = large_bonus_now(pb, building)
                value = max(value, bonus * min(1.0, 4.0 / max(1.0, rounds_left)), 0.3)
            for _ in range(building.max_workers):
                items.append((1, value, "building", building))
        return items

    def best_assignment(self, pb, workers, mv):
        items = self.worker_items(pb, mv)
        capacity = min(workers, sum(item[0] for item in items))
        # 0/1 knapsack with reconstruction
        table = [[0.0] * (capacity + 1) for _ in range(len(items) + 1)]
        for i, (weight, value, _, _) in enumerate(items, start=1):
            previous, row = table[i - 1], table[i]
            for w in range(capacity + 1):
                row[w] = previous[w]
                if weight <= w and previous[w - weight] + value > row[w]:
                    row[w] = previous[w - weight] + value
        chosen = []
        w = capacity
        for i in range(len(items), 0, -1):
            if table[i][w] != table[i - 1][w]:
                chosen.append(items[i - 1])
                w -= items[i - 1][0]
        return table[len(items)][capacity], chosen

    # -- role evaluation -----------------------------------------------------

    def settle_gain(self, pb, privileged, rounds_left, mv):
        if len(pb.plantations) >= 12:
            return 0.0
        city = self.game.board.city
        options = list(city.available_plantations)
        if (privileged or pb.active(BT.CONSTRUCTION_HUT)) and city.remaining_quarries > 0:
            options.append(PT.QUARRY)
        if not options:
            return 0.0
        gain = max(self.plantation_value(pb, option, rounds_left, mv) for option in options)
        if pb.active(BT.HACIENDA) and len(pb.plantations) < 11:
            gain += 0.4 * gain
        if pb.active(BT.HOSPICE):
            gain += 0.6 * min(1.0, rounds_left / 6.0)
        return gain

    def mayor_gains(self, rounds_left, mv):
        city = self.game.board.city
        order = order_from(self.game, self.name)
        n = len(order)
        gains = {}
        for index, name in enumerate(order):
            pb = self.game.board.players[name]
            extra = city.available_workers // n + (1 if city.available_workers % n > index else 0) + (1 if index == 0 else 0)
            before, _ = self.best_assignment(pb, pb.workers, mv)
            after, _ = self.best_assignment(pb, pb.workers + extra, mv)
            gains[name] = (after - before) * rounds_left * 0.6 + 0.1 * extra
        return gains

    def builder_gain(self, pb, discount, rounds_left, mv):
        best = 0.0
        for building, price in self.build_options(pb, discount).items():
            best = max(best, self.building_value(pb, building, rounds_left, mv) - max(0, price) * mv)
        return best

    def craft_gain(self, pb, privileged, mv):
        supply = self.game.board.city.available_crops
        value, types, best_bonus = 0.0, 0, 0.0
        for crop, amount in pb.production_potential().items():
            produced = min(amount, supply[crop])
            if produced > 0:
                types += 1
                gv = good_value(pb, crop, mv)
                value += produced * gv * 0.85
                if supply[crop] > produced:
                    best_bonus = max(best_bonus, gv)
        if pb.active(BT.FACTORY):
            value += FACTORY_MONEY[min(types, 5)] * mv
        if privileged:
            value += best_bonus
        return value

    def trade_gains(self, mv):
        market = list(self.game.board.city.market)
        gains = {}
        for index, name in enumerate(order_from(self.game, self.name)):
            gains[name] = 0.0
            if len(market) >= 4:
                continue
            pb = self.game.board.players[name]
            office = pb.active(BT.OFFICE)
            bonus = (1 if index == 0 else 0) + (1 if pb.active(BT.SMALL_MARKET) else 0) + (2 if pb.active(BT.LARGE_MARKET) else 0)
            sellable = [c for c, count in pb.crops.items() if count > 0 and (office or c not in market)]
            if not sellable:
                continue
            crop = max(sellable, key=int)
            price = int(crop) + bonus
            if price > 0:
                gains[name] = price * mv - 0.35 * good_value(pb, crop, mv)
                market.append(crop)
        return gains

    def captain_gains(self, mv):
        """Simulate a captain phase greedily; returns VP-equivalent per player."""
        game = self.game
        ships = [[ship.capacity, ship.crop_type, ship.amount] for ship in game.board.city.ships]
        order = order_from(game, self.name)
        goods = {name: dict(game.board.players[name].crops) for name in order}
        wharf = {name: game.board.players[name].active(BT.WHARF) for name in order}
        harbor = {name: game.board.players[name].active(BT.HARBOR) for name in order}
        points = {name: 0.0 for name in order}
        bonus_given = False
        loaded_any = True
        while loaded_any:
            loaded_any = False
            for index, name in enumerate(order):
                best = None  # (amount, crop, ship index or -1 for wharf)
                on_ships = {ship[1] for ship in ships if ship[1] is not None}
                for crop, count in goods[name].items():
                    if count <= 0:
                        continue
                    for i, (capacity, ship_crop, amount) in enumerate(ships):
                        if amount >= capacity:
                            continue
                        if ship_crop == crop or (ship_crop is None and crop not in on_ships):
                            load = min(count, capacity - amount)
                            if best is None or load > best[0]:
                                best = (load, crop, i)
                    if wharf[name] and (best is None or count > best[0] + 1):
                        best = (count, crop, -1)
                if best is None:
                    continue
                loaded_any = True
                load, crop, i = best
                goods[name][crop] -= load
                if i == -1:
                    wharf[name] = False
                else:
                    ships[i][1] = crop
                    ships[i][2] += load
                points[name] += load + (1 if harbor[name] else 0)
                if index == 0 and not bonus_given:
                    points[name] += 1
                    bonus_given = True
        gains = {}
        for name in order:
            pb = game.board.players[name]
            storage = (1 if pb.active(BT.SMALL_WAREHOUSE) else 0) + (2 if pb.active(BT.LARGE_WAREHOUSE) else 0)
            left = sorted((count for count in goods[name].values() if count > 0), reverse=True)
            lost = sum(left[storage + 1:]) + sum(count - 1 for count in left[storage:storage + 1])
            gains[name] = points[name] - 0.4 * lost
        return gains

    def role_score(self, role, rounds_left, mv):
        game = self.game
        me = self.name
        others = [name for name in game.board.players if name != me]
        players = game.board.players
        rtype = role.type
        if rtype == RT.SETTLER:
            mine = self.settle_gain(players[me], True, rounds_left, mv)
            theirs = [self.settle_gain(players[o], False, rounds_left, mv) * 0.7 for o in others]
        elif rtype == RT.MAYOR:
            gains = self.mayor_gains(rounds_left, mv)
            mine, theirs = gains[me], [gains[o] for o in others]
        elif rtype == RT.BUILDER:
            mine = self.builder_gain(players[me], 1, rounds_left, mv)
            theirs = [self.builder_gain(players[o], 0, rounds_left, mv) for o in others]
        elif rtype == RT.CRAFTSMAN:
            mine = self.craft_gain(players[me], True, mv)
            theirs = [self.craft_gain(players[o], False, mv) for o in others]
        elif rtype == RT.TRADER:
            gains = self.trade_gains(mv)
            weight = self._weight("trading_weight", rounds_left)
            mine, theirs = gains[me] * weight, [gains[o] * weight for o in others]
        elif rtype == RT.CAPTAIN:
            gains = self.captain_gains(mv)
            weight = self._weight("shipping_weight", rounds_left)
            mine, theirs = gains[me] * weight, [gains[o] * weight for o in others]
        else:  # prospector
            mine, theirs = mv, [0.0]
        bias = self._bias("role_bias", rtype.name, rounds_left)
        return mine - 0.8 * sum(theirs) / max(1, len(theirs)) + role.coins * mv + bias

    # -- callbacks -----------------------------------------------------------

    def select_role(self, roles):
        if self.forced_roles:
            return self.forced_roles.pop(0)
        if self.game is None or self._explore():
            return self.rng.choice(roles)
        rounds_left, mv = self._context()
        return max(roles, key=lambda role: self.role_score(role, rounds_left, mv))

    def select_building(self, buildings):
        if self.forced_building is not None:
            (forced,), self.forced_building = self.forced_building, None
            return next((b for b in buildings if b.type == forced), None)
        if not buildings:
            return None
        if self._explore():
            return self.rng.choice(list(buildings.keys()) + [None])
        pb = self._me()
        rounds_left, mv = self._context()
        best, best_value = None, 0.0
        for building, price in buildings.items():
            value = self.building_value(pb, building, rounds_left, mv) - max(0, price) * mv
            if value > best_value:
                best, best_value = building, value
        return best

    def select_plantation(self, plantations):
        if not plantations:
            return None
        if self._explore():
            return self.rng.choice(plantations)
        pb = self._me()
        rounds_left, mv = self._context()
        return max(plantations, key=lambda p: self.plantation_value(pb, p, rounds_left, mv))

    def get_additional_plantation(self):
        if self._explore():
            return self.rng.choice([True, False])
        return len(self._me().plantations) < 11

    def activate_plantation(self, plantation):
        return True

    def assign_workers(self, plantations, buildings, workers):
        for plantation in plantations:
            plantation.active = False
        for building in buildings:
            buildings[building] = 0

        remaining = workers
        if not self._explore():
            _, mv = self._context()
            pb = self._me()
            _, chosen = self.best_assignment(pb, workers, mv)
            for weight, _, kind, payload in chosen:
                if kind == "pair":
                    plantation = next(p for p in plantations if not p.active and p.type == CROP_PLANTATION[payload])
                    building = next(b for b in buildings if PRODUCTION_BUILDINGS.get(b.type) == payload and buildings[b] < b.max_workers)
                    plantation.active = True
                    buildings[building] += 1
                elif kind == "plantation":
                    next(p for p in plantations if not p.active and p.type == payload).active = True
                else:
                    buildings[payload] += 1
                remaining -= weight

        # place everyone left over (placing all colonists is mandatory)
        spots = [p for p in plantations if not p.active]
        spots += [b for b in buildings for _ in range(b.max_workers - buildings[b])]
        self.rng.shuffle(spots)
        for spot in spots[:max(0, remaining)]:
            if isinstance(spot, Plantation):
                spot.active = True
            else:
                buildings[spot] += 1
        return (plantations, buildings)

    def select_bonus_crop(self, bonus):
        if self._explore():
            return self.rng.choice(bonus)
        _, mv = self._context()
        pb = self._me()
        return max(bonus, key=lambda crop: good_value(pb, crop, mv))

    def select_crop_to_sale(self, crop_prices):
        if not crop_prices:
            return None
        if self._explore():
            return self.rng.choice(list(crop_prices.keys()) + [None])
        crop = max(crop_prices, key=lambda c: crop_prices[c])
        return crop if crop_prices[crop] > 0 else None

    def select_shipment(self, crops):
        if self._explore():
            return self.rng.choice(crops)
        pb = self._me()
        ships = {ship.type: ship for ship in self.game.board.city.ships} if self.game else {}

        def score(option):
            crop, ship_type = option
            held = pb.crops[crop]
            if ship_type in ships:
                ship = ships[ship_type]
                load = min(held, ship.capacity - ship.amount)
                # prefer filling a ship (it sails and frees space) and leaving less behind
                return load - 0.1 * (held - load) + (0.2 if ship.amount + load == ship.capacity else 0.0)
            return held - 1.5  # keep the wharf for when it is really needed

        return max(crops, key=score)

    def select_crop_to_keep_in_warehouse(self, crops):
        if not crops:
            return None
        if self._explore():
            return self.rng.choice(list(crops))
        _, mv = self._context()
        pb = self._me()
        return max(crops, key=lambda crop: crops[crop] * good_value(pb, crop, mv))

    def select_crop_to_keep_on_the_beach(self, crops):
        if not crops:
            return None
        if self._explore():
            return self.rng.choice(list(crops))
        _, mv = self._context()
        pb = self._me()
        return max(crops, key=lambda crop: good_value(pb, crop, mv))


# ---------------------------------------------------------------------------
# Search player (levels 4-5)
# ---------------------------------------------------------------------------

def clone_game(game, rng):
    """Deep copy of the game without the player objects, with the hidden
    plantation deck re-shuffled (the AI must not know its order)."""
    memo = {id(game.players): {}, id(game.display): None}
    clone = copy.deepcopy(game, memo)
    rng.shuffle(clone.board.city.plantations_storage)
    return clone


class SearchAI(HeuristicAI):
    def __init__(self, time_budget=1.0, horizon_rounds=1, rollout_epsilon=0.0,
                 min_simulations=2, max_simulations=100000, exploration=1.0,
                 endgame_horizon=0.0, endgame_max_simulations=None, rng=None, label="Search AI",
                 heuristics=None):
        super().__init__(epsilon=0.0, rng=rng, label=label, heuristics=heuristics)
        self.time_budget = time_budget
        self.horizon_rounds = horizon_rounds
        self.rollout_epsilon = rollout_epsilon
        self.min_simulations = min_simulations
        self.max_simulations = max_simulations
        self.exploration = exploration
        # when fewer than this many rounds seem left, roll out to the very end
        self.endgame_horizon = endgame_horizon
        # simulation cap for the (slower, play-to-the-end) endgame decisions
        self.endgame_max_simulations = endgame_max_simulations
        self.last_simulations = 0
        self._eval_weights = None

    def _simulate(self, role_index, horizon):
        clone = clone_game(self.game, self.rng)
        for name in clone.board.players:
            policy = HeuristicAI(epsilon=self._rollout_epsilon(name), rng=self.rng, heuristics=self.heuristics)
            policy.attach(clone, name)
            policy.board = clone.board.players[name]
            clone.players[name] = policy
        clone.players[self.name].forced_roles = [clone.board.city.available_roles[role_index]]
        clone.play_round(clone.selector_index)
        rounds = 1
        while not clone.game_over and rounds < horizon:
            clone.play_round()
            rounds += 1
        return relative_value(clone, self.name, self._eval_weights)

    def _rollout_epsilon(self, name):
        """Random-move chance in the simulated games: rollout_epsilon_self for my own moves, if set."""
        if name == self.name and "rollout_epsilon_self" in self.heuristics:
            return self.heuristics["rollout_epsilon_self"]
        return self.rollout_epsilon

    def _set_eval_weights(self):
        """eval_weight: how the search judges the simulated positions, for the current phase."""
        phase = self._phase(remaining_rounds(self.game))
        self._eval_weights = {key: phase_value(value, phase, 1.0 if key != "leader" else 0.5)
                              for key, value in self._profile().get("eval_weight", {}).items()} or None

    def _search(self, k, simulate, limit, time_budget=None):
        """UCB1 over k options; simulate(i) plays option i out and returns its value."""
        time_budget = self.time_budget if time_budget is None else time_budget
        visits = [0] * k
        totals = [0.0] * k
        samples = []
        start = time.perf_counter()
        simulations = 0
        display = getattr(self.game, "display", None)
        while simulations < limit:
            if display is not None:
                display.pump()  # keep the window responsive while thinking
            if simulations >= self.min_simulations * k and time.perf_counter() - start >= time_budget:
                break
            if simulations < k:
                index = simulations
            else:
                mean = sum(samples) / len(samples)
                spread = max(1.0, math.sqrt(sum((s - mean) ** 2 for s in samples) / len(samples)))
                log_n = math.log(simulations)
                index = max(range(k), key=lambda i: totals[i] / visits[i]
                            + self.exploration * spread * math.sqrt(log_n / visits[i]))
            value = simulate(index)
            visits[index] += 1
            totals[index] += value
            samples.append(value)
            simulations += 1
        self.last_simulations = simulations
        self.total_simulations = getattr(self, "total_simulations", 0) + simulations
        self.decisions = getattr(self, "decisions", 0) + 1
        return totals, visits

    def _horizon(self):
        horizon = self.horizon_rounds
        if self.endgame_horizon and remaining_rounds(self.game) <= self.endgame_horizon:
            horizon = 100  # play the game out to the end
        limit = self.max_simulations
        if horizon == 100 and self.endgame_max_simulations:
            limit = self.endgame_max_simulations
        return horizon, limit

    def _policy_clone(self):
        clone = clone_game(self.game, self.rng)
        for name in clone.board.players:
            policy = HeuristicAI(epsilon=self._rollout_epsilon(name), rng=self.rng, heuristics=self.heuristics)
            policy.attach(clone, name)
            policy.board = clone.board.players[name]
            clone.players[name] = policy
        return clone

    def _simulate_build(self, choice, horizon):
        """Play the rest of the Builder phase with my purchase forced, then the round and horizon."""
        clone = self._policy_clone()
        clone.players[self.name].forced_building = (choice,)
        clone.resume_builder(clone.builder_index(self.name))
        clone.play_round(clone.selector_index + 1)
        rounds = 1
        while not clone.game_over and rounds < horizon:
            clone.play_round()
            rounds += 1
        return relative_value(clone, self.name, self._eval_weights)

    def select_building(self, buildings):
        """search_builds = N > 0: the N best buildings by the heuristic value, and building
        nothing, are compared by simulation (build_search_share of the role budget)."""
        profile = self._profile()
        width = int(phase_value(profile.get("search_builds", 0), self._phase(remaining_rounds(self.game))
                                if self.game is not None else "opening", 0)) if self.game is not None else 0
        if width <= 0 or not buildings or self.forced_building is not None:
            return super().select_building(buildings)
        pb = self._me()
        rounds_left, mv = self._context()
        ranked = sorted(buildings.items(), key=lambda item: -(self.building_value(pb, item[0], rounds_left, mv)
                                                               - max(0, item[1]) * mv))
        options = [building.type for building, _ in ranked[:width]] + [None]
        horizon, limit = self._horizon()
        share = profile.get("build_search_share", 0.3)
        self._set_eval_weights()
        totals, visits = self._search(len(options), lambda i: self._simulate_build(options[i], horizon),
                                      max(len(options) * self.min_simulations, int(limit * share)),
                                      self.time_budget * share)
        best = max(range(len(options)), key=lambda i: (totals[i] / visits[i], visits[i]))
        return next((b for b in buildings if b.type == options[best]), None)

    def select_role(self, roles):
        if self.forced_roles:
            return self.forced_roles.pop(0)
        if self.game is None or len(roles) == 1:
            return super().select_role(roles)
        assert self.game.turn_order[self.game.selector_index] == self.name

        horizon = self.horizon_rounds
        if self.endgame_horizon and remaining_rounds(self.game) <= self.endgame_horizon:
            horizon = 100  # play the game out to the end
        limit = self.max_simulations
        if horizon == 100 and self.endgame_max_simulations:
            limit = self.endgame_max_simulations

        self._set_eval_weights()
        totals, visits = self._search(len(roles), lambda index: self._simulate(index, horizon), limit)
        k = len(roles)
        # search_role_weight > 0: the role preferences of the heuristics also count in the
        # real choice (otherwise they only steer the simulated play)
        rounds_left = remaining_rounds(self.game)
        role_weight = phase_value(self._profile().get("search_role_weight", 0.0), self._phase(rounds_left), 0.0)
        bonus = [role_weight * self._bias("role_bias", roles[i].type.name, rounds_left) if role_weight else 0.0
                 for i in range(k)]
        best = max(range(k), key=lambda i: (totals[i] / visits[i] + bonus[i], visits[i]))
        # kept for the neural-network recorder: what the search thought of every role
        self.last_search = {"options": [r.type.name for r in roles],
                            "values": [round(totals[i] / visits[i] + bonus[i], 3) for i in range(k)],
                            "visits": list(visits)}
        return roles[best]


# ---------------------------------------------------------------------------

LEVEL_NAMES = {1: "Novice", 2: "Casual", 3: "Skilled", 4: "Expert", 5: "Master", 6: "World Champion"}
MAX_LEVEL = 6


def create_ai(level, time_scale=1.0, seed=None, simulations=None, endgame_simulations=None, heuristics=None):
    """Create an AI player. level: 1 (easiest) .. 6 (world champion).

    time_scale multiplies the thinking time of the search levels 4-6
    (0.4 s, 3 s and 10 s per role choice).
    simulations: give the search levels a fixed number of simulations per
    role choice instead of a time budget, so their strength does not depend
    on how fast the computer is (used for experiments); endgame_simulations
    is the cap for the endgame decisions that play the game out to the end
    (at 3 s per move a typical PC manages ~400 and ~150).
    heuristics: strategy settings (see load_heuristics); by default the
    strategy in heuristics.json."""
    rng = random.Random(seed)
    label = f"AI level {level} ({LEVEL_NAMES.get(level, '?')})"
    if heuristics is None:
        heuristics = load_heuristics()
    if level <= 1:
        return HeuristicAI(epsilon=0.75, rng=rng, label=label, heuristics=heuristics)
    if level == 2:
        return HeuristicAI(epsilon=0.3, rng=rng, label=label, heuristics=heuristics)
    if level == 3:
        return HeuristicAI(epsilon=0.0, rng=rng, label=label, heuristics=heuristics)
    if level == 4:
        settings = dict(time_budget=0.4 * time_scale, horizon_rounds=1, rollout_epsilon=0.0,
                        min_simulations=2, exploration=0.7)
    else:
        seconds = 3.0 if level == 5 else 10.0
        settings = dict(time_budget=seconds * time_scale, horizon_rounds=2, rollout_epsilon=0.0,
                        min_simulations=6, exploration=1.0, endgame_horizon=3.5)
    # search settings that a heuristics file may change (levels 4-6)
    settings["exploration"] *= heuristics.get("exploration_scale", 1.0)
    settings["rollout_epsilon"] = heuristics.get("rollout_epsilon", settings["rollout_epsilon"])
    if simulations:
        settings.update(time_budget=float("inf"), max_simulations=simulations,
                        endgame_max_simulations=endgame_simulations or simulations)
    return SearchAI(rng=rng, label=label, heuristics=heuristics, **settings)
