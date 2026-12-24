"""Board snapshots for the neural-network bot (plain Python, no torch needed).

snapshot(game, name) turns the public game state into a small dict of raw
numbers, seen from player `name`. The self-play recorder stores these dicts
(with the decision taken), and neural.encode() turns one into the input
vector of the network. Keeping the raw dict separate means the encoding can
change without replaying any games.
"""
from board import Role, Building, Plantation, Crop
from ai import remaining_rounds, order_from

ROLES = [r.name for r in Role.RoleType if r != Role.RoleType.INVALID]            # 7
BUILDINGS = [b.name for b in Building.BuildingType if b != Building.BuildingType.INVALID]  # 23
PLANTATIONS = [p.name for p in Plantation.PlantationType]                         # 6 (with QUARRY)
CROPS = [c.name for c in Crop.CropType]                                           # 5


def _player(pb):
    plantations = {}
    for p in pb.plantations:
        total, active = plantations.get(p.type.name, (0, 0))
        plantations[p.type.name] = (total + 1, active + (1 if p.active else 0))
    return {
        "money": pb.money,
        "vp": pb.export_points,
        "score": pb.score(),
        "workers": pb.workers,
        "unemployed": pb.unemployed_workers(),
        "free_spaces": pb.free_building_spaces(),
        "plantations": {k: list(v) for k, v in plantations.items()},
        "buildings": {b.type.name: n for b, n in pb.buildings.items()},
        "crops": {c.name: n for c, n in pb.crops.items() if n},
        "role": pb.selected_role.type.name if pb.selected_role is not None else None,
        "production": {c.name: n for c, n in pb.production_potential().items() if n},
    }


def snapshot(game, name):
    """The public state, seen from `name` (players listed from `name` in turn order)."""
    city = game.board.city
    deck = {}
    for p in city.plantations_storage:
        deck[p.name] = deck.get(p.name, 0) + 1
    order = order_from(game, name)
    return {
        "me": name,
        "order": order,
        "governor": game.turn_order[0],
        "selector": game.turn_order[game.selector_index],
        "round": getattr(city, "round", 0),
        "rounds_left": round(remaining_rounds(game), 2),
        "city": {
            "roles": {r.type.name: r.coins for r in city.available_roles},
            "buildings": {b.type.name: n for b, n in city.available_buildings.items()},
            "quarries": city.remaining_quarries,
            "face_up": [p.name for p in city.available_plantations],
            "deck": deck,
            "supply": {c.name: n for c, n in city.available_crops.items()},
            "market": [c.name for c in city.market],
            "points": city.available_points,
            "colonists": city.total_workers,
            "ship_colonists": city.available_workers,
            "ships": [[s.capacity, s.crop_type.name if s.crop_type is not None else None, s.amount]
                      for s in city.ships],
        },
        "players": {n: _player(game.board.players[n]) for n in order},
    }
