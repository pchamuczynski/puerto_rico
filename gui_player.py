"""Human player controlled with the mouse in the pygame board window.

Falls back to the terminal (HumanPlayer) when no board window is open."""
from board import Plantation, Ship
from player import HumanPlayer

PT = Plantation.PlantationType


def nice(value):
    return str(value).replace("_", " ").title()


class GUIPlayer(HumanPlayer):
    def __init__(self, name):
        super().__init__(name)
        self.game = None

    def attach(self, game, name):
        self.game = game
        self.name = name

    @property
    def screen(self):
        return self.game.display if self.game is not None else None

    def _pb(self):
        return self.game.board.players[self.name]

    def _ask(self, message, buttons=(), targets=None, badges=None):
        return self.screen.ask(self.name, message, buttons, targets, badges)

    def _choose(self, message, options):
        """Pick one value from buttons [(label, value)]."""
        _, value, _ = self._ask(message, options)
        return value

    def _goods(self):
        goods = [f"{nice(crop)} {amount}" for crop, amount in self._pb().crops.items() if amount > 0]
        return ", ".join(goods) if goods else "none"

    # -- roles -----------------------------------------------------------------

    def select_role(self, available_roles):
        if self.screen is None:
            return super().select_role(available_roles)

        def targets(screen):
            return [(rect, role) for role, rect in screen.city.role_rects
                    if any(role is available for available in available_roles)]

        _, role, _ = self._ask("Choose a role: click one of the available roles on the board.\n"
                               "Doubloons lying on a role (+N) go to you.", targets=targets)
        return role

    # -- builder ---------------------------------------------------------------

    def select_building(self, buildings):
        if self.screen is None:
            return super().select_building(buildings)
        money = self._pb().money
        if not buildings:
            self._choose(f"Builder: you cannot build anything right now ({money} doubloons).", [("OK", None)])
            return None

        def targets(screen):
            return [(rect, building) for building, rect in screen.city.building_rects.items() if building in buildings]

        def badges(screen):
            return [(rect, f"{buildings[building]}$") for building, rect in screen.city.building_rects.items()
                    if building in buildings]

        _, building, _ = self._ask(f"Builder: click a highlighted building to buy it. You have {money} doubloons; "
                                   "your price (after discounts) is shown on each building.",
                                   [("Don't build", None)], targets, badges)
        return building

    # -- settler ---------------------------------------------------------------

    def select_plantation(self, plantations):
        if self.screen is None:
            return super().select_plantation(plantations)
        if not plantations:
            self._choose("Settler: there are no plantations left to take.", [("OK", None)])
            return None

        def targets(screen):
            result = [(rect, ptype) for _, ptype, rect in screen.city.plantation_rects if ptype in plantations]
            if PT.QUARRY in plantations and screen.city.quarry_rect is not None:
                result.append((screen.city.quarry_rect, PT.QUARRY))
            return result

        message = "Settler: click one of the available plantations to take it."
        buttons = []
        if PT.QUARRY in plantations:
            message += " You may also take a quarry (the grey tile)."
            buttons.append(("Take quarry", PT.QUARRY))
        buttons.append(("Take nothing", None))
        _, plantation, _ = self._ask(message, buttons, targets)
        return plantation

    def get_additional_plantation(self):
        if self.screen is None:
            return super().get_additional_plantation()
        return self._choose("Hacienda: take an extra random plantation from the face-down stack?",
                            [("Yes", True), ("No", False)])

    def activate_plantation(self, plantation):
        if self.screen is None:
            return super().activate_plantation(plantation)
        return self._choose(f"Hospice: put a free colonist on your new {nice(plantation)} plantation?",
                            [("Yes", True), ("No", False)])

    # -- mayor -----------------------------------------------------------------

    def assign_workers(self, plantations, buildings, workers):
        if self.screen is None:
            return super().assign_workers(plantations, buildings, workers)
        pb = self._pb()
        pb.buildings = buildings  # draw the assignment being edited

        while True:
            placed = sum(1 for p in plantations if p.active) + sum(buildings.values())
            free = workers - placed
            empty = sum(1 for p in plantations if not p.active) + sum(b.max_workers - n for b, n in buildings.items())
            can_finish = free <= 0 or empty == 0
            message = (f"Mayor: you have {workers} colonists, {max(free, 0)} still to place. "
                       "Left-click an empty plantation or building slot on your board to place a colonist, "
                       "right-click (or left-click a full one) to take it back.")
            if not can_finish:
                message += "\nAll colonists must be placed while there is room."

            def targets(screen):
                view = screen.player_boards[self.name]
                return [(rect, p) for p, rect in view.plantation_rects] + list(
                    (rect, b) for b, rect in view.building_rects.items())

            kind, value, mouse_button = self._ask(
                message, [("Auto place", "auto"), ("Remove all", "clear"), ("Done", "done", can_finish)], targets)

            if kind == "button":
                if value == "done":
                    return (plantations, buildings)
                if value == "clear":
                    for p in plantations:
                        p.active = False
                    for b in buildings:
                        buildings[b] = 0
                if value == "auto":
                    from ai import HeuristicAI
                    helper = HeuristicAI()
                    helper.attach(self.game, self.name)
                    helper.assign_workers(plantations, buildings, workers)
                continue

            if isinstance(value, Plantation):
                if mouse_button == 1 and not value.active and free > 0:
                    value.active = True
                else:
                    value.active = False
            else:
                if mouse_button == 1 and buildings[value] < value.max_workers and free > 0:
                    buildings[value] += 1
                elif buildings[value] > 0:
                    buildings[value] -= 1

    # -- craftsman / trader ----------------------------------------------------

    def select_bonus_crop(self, bonus_crops):
        if self.screen is None:
            return super().select_bonus_crop(bonus_crops)
        return self._choose("Craftsman privilege: take one extra good of a kind you just produced.",
                            [(nice(crop), crop) for crop in bonus_crops] + [("No thanks", None)])

    def select_crop_to_sale(self, crop_prices):
        if self.screen is None:
            return super().select_crop_to_sale(crop_prices)
        options = [(f"{nice(crop)} for {price}$", crop) for crop, price in crop_prices.items()]
        return self._choose(f"Trader: sell one good to the trading house? Your goods: {self._goods()}.",
                            options + [("Don't sell", None)])

    # -- captain ---------------------------------------------------------------

    def select_shipment(self, crops):
        if self.screen is None:
            return super().select_shipment(crops)
        ships = {ship.type: ship for ship in self.game.board.city.ships}
        held = self._pb().crops
        options = []
        for crop, ship_type in crops:
            if ship_type == Ship.ShipType.WHARF:
                label = f"{nice(crop)} -> wharf (all {held[crop]})"
            else:
                ship = ships[ship_type]
                load = min(held[crop], ship.capacity - ship.amount)
                label = f"{nice(crop)} -> ship {ship.capacity} ({ship.amount}/{ship.capacity}), loads {load}"
            options.append((label, (crop, ship_type)))
        return self._choose(f"Captain: you must load goods onto a ship (1 VP per good). Your goods: {self._goods()}.",
                            options)

    def select_crop_to_keep_in_warehouse(self, crops):
        if self.screen is None:
            return super().select_crop_to_keep_in_warehouse(crops)
        return self._choose("Warehouse: choose a kind of good to keep in full.",
                            [(f"{nice(crop)} ({amount})", crop) for crop, amount in crops.items()])

    def select_crop_to_keep_on_the_beach(self, crops):
        if self.screen is None:
            return super().select_crop_to_keep_on_the_beach(crops)
        return self._choose("End of captain phase: you may keep one single good. "
                            "All other goods that are not in a warehouse are lost.",
                            [(f"{nice(crop)} (you have {amount})", crop) for crop, amount in crops.items()])
