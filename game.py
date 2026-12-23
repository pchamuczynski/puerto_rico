#!/usr/bin/python3
try:
    from display import *
except ImportError:  # pygame is optional - the game runs headless without it
    pass
from board import *
from player import RandomPlayer, HumanPlayer
import random
from copy import copy

def update_board_view(board, display):
    if display is not None:
        display.draw(board)

def open_board_window(player_names):
    """Open the pygame board window, or return None if pygame is missing."""
    try:
        screen = GameScreen(player_names)
    except NameError:
        print("pygame is not installed - playing without the board window.")
        print("Install it with:  sudo apt install python3-pygame")
        return None
    except Exception as error:
        print(f"Could not open the board window ({error}) - playing without it.")
        return None
    # human prompts must keep the window responsive while waiting for input
    import player
    player.input = screen.input
    return screen


def nice(value):
    """SMALL_INDIGO_PLANT -> Small indigo plant"""
    return str(value).replace("_", " ").capitalize()


class Game:
    def __init__(self, players, show_board=False):
        self.players = players
        self.board = GameState(list(players.keys()))
        self.turn_order = list(players.keys())
        self.rounds_played = 0
        self.removed_roles = []
        self.__refresh_plantations()
        self.game_over_condition = "Unknown"
        self.game_over = False
        self.selector_index = 0
        self.display = None
        if show_board:
            self.display = open_board_window(list(players.keys()))
        
    def play(self, verbose=True):
        self.game_over = False
        self.board.city.round = 0
        for player_name, player in self.players.items():
            player.board(self.board.players[player_name])
            # AI players get read access to the whole (public) game state
            if hasattr(player, "attach"):
                player.attach(self, player_name)

        while not self.game_over:
            self.play_round()

        if self.display is not None:
            self._log(f"Game over: {self.game_over_condition}")
        update_board_view(self.board, self.display)
        scores = {player_name : self.board.players[player_name].score() for player_name in self.players}
        if verbose:
            print(f"Game over after {self.rounds_played} rounds by {self.game_over_condition}")
            print(f"Scores: {scores}")
            if any(isinstance(player, HumanPlayer) for player in self.players.values()):
                input("Press Enter to continue...")
        return (self.rounds_played, scores)

    def play_round(self, start_index=0):
        """Play one round of role selections. start_index > 0 resumes a round
        in the middle (used by AI simulations cloned mid-round)."""
        if start_index == 0:
            self.board.city.round += 1
            for player in self.board.players.values():
                player.selected_role = None
                player.governor = False
            self.board.players[self.turn_order[0]].governor = True
            if self.display is not None:
                self.display.new_round(self.board.city.round, self.turn_order[0])

        for index in range(start_index, len(self.turn_order)):
            self.selector_index = index
            update_board_view(self.board, self.display)
            self.__play_turn(self.turn_order[index])

        self.selector_index = 0
        self.rounds_played += 1
        self.turn_order.append(self.turn_order.pop(0))
        for role in self.board.city.available_roles:
            role.coins += 1
        self.board.city.available_roles.extend(self.removed_roles)
        self.removed_roles = []

    def _log(self, message):
        """Add a line to the game log panel (no-op without a window)."""
        if self.display is not None:
            self.display.announce(message, pause=False)

    def __refresh_plantations(self):
        required_plantations = len(self.board.players) + 1
        self.board.city.rejected_plantations.extend(self.board.city.available_plantations)
        if len(self.board.city.plantations_storage) >= required_plantations:
            self.board.city.available_plantations = self.board.city.plantations_storage[:required_plantations]
            self.board.city.plantations_storage = self.board.city.plantations_storage[required_plantations:]
        else:
            self.board.city.available_plantations = self.board.city.plantations_storage
            self.board.city.plantations_storage = []

    def __play_turn(self, player_name):       
        available_roles = self.board.city.available_roles
        player = self.players[player_name]
        role = player.select_role(available_roles)
        self.board.players[player_name].selected_role = role
        if self.display is not None:
            coins = f" (+{role.coins} doublons)" if role.coins else ""
            self.display.announce(f"{player_name} takes {nice(role.type)}{coins}",
                                  pause=not isinstance(player, HumanPlayer), role=True)
        update_board_view(self.board, self.display)
        self.board.players[player_name].money += role.coins
        role.coins = 0
        available_roles.remove(role)
        self.removed_roles.append(role)
        turn_order = self.turn_order[self.turn_order.index(player_name):] + self.turn_order[:self.turn_order.index(player_name)]
        
        if role.type == Role.RoleType.CAPTAIN:
            self.__play_captain(turn_order)
        elif role.type == Role.RoleType.MAYOR:
            self.__play_mayor(turn_order)
        elif role.type == Role.RoleType.TRADER:
            self.__play_trader(turn_order)
        elif role.type == Role.RoleType.BUILDER:
            self.__play_builder(turn_order)
        elif role.type == Role.RoleType.PROSPECTOR:
            self.__play_prospector(turn_order)
        elif role.type == Role.RoleType.SETTLER:
            self.__play_settler(turn_order)
        elif role.type == Role.RoleType.CRAFTSMAN:
            self.__play_craftsman(turn_order)
            
    def __play_captain(self, turn_order):
        skipped = 0
        # print(f"Ships:")
        # [print(f"{ship.type} ({ship.amount}/{ship.capacity})") for ship in self.board.city.ships]
        # once per captain phase (not once per loading pass)
        wharf_used = {player_name : False for player_name in turn_order}
        captain_bonus = 1
        while skipped < len(turn_order):
            skipped = 0
            for index, player_name in enumerate(turn_order):
                update_board_view(self.board, self.display)
                # print(f"Shipment for player {player_name}")
                player_board = self.board.players[player_name]
                loaded = []
                available_ships = [ship for ship in self.board.city.ships if ship.amount < ship.capacity]
                # print(f"Available ships: {available_ships}")

                for ship in self.board.city.ships:
                    if ship.crop_type != None:
                        loaded.append(ship.crop_type)
                shipments = []
                
                for crop_type in player_board.crops:
                    update_board_view(self.board, self.display)
                    if player_board.crops[crop_type] == 0:
                        continue
                    for ship in available_ships:
                        if ship.crop_type == crop_type:
                            shipments.append((crop_type, ship.type))
                        elif ship.crop_type == None and crop_type not in loaded:
                            shipments.append((crop_type, ship.type))
                    if player_board.active(Building.BuildingType.WHARF) and not wharf_used[player_name]:
                        shipments.append((crop_type, Ship.ShipType.WHARF))
                            
                if len(shipments) == 0:
                    # print(f"Player {player_name} has no shipments to send")
                    skipped += 1
                    continue
                
                # print(f"{player_name} crops to send:")
                # [print(f"{crop_type} ({amount})") for crop_type, amount in player_board.crops.items()]
                
                (crop_type, ship_type) = self.players[player_name].select_shipment(shipments)
                # print(f"{player_name} selected {crop_type} on Ship {ship_type}")
                amount_to_load = 0
                if ship_type == Ship.ShipType.WHARF:
                    wharf_used[player_name] = True
                    amount_to_load = player_board.crops[crop_type]
                    self.board.city.available_crops[crop_type] += amount_to_load  # the wharf ship sails at once
                else:
                    ship = [ship for ship in self.board.city.ships if ship.type == ship_type][0]
                    amount_to_load = min(player_board.crops[crop_type], ship.capacity - ship.amount)
                    ship.amount += amount_to_load
                    ship.crop_type = crop_type
                player_board.crops[crop_type] -= amount_to_load
                points = amount_to_load
                if index == 0:
                    points += captain_bonus
                    captain_bonus = 0
                if player_board.active(Building.BuildingType.HARBOR):
                    points += 1
                player_board.export_points += points
                where = "the wharf" if ship_type == Ship.ShipType.WHARF else f"the {int(ship_type)}-ship"
                self._log(f"  {player_name} ships {amount_to_load} {nice(crop_type)} on {where} (+{points} VP)")
                self.board.city.available_points -= points
                # print(f"{player_name} sent {amount_to_load} {crop_type} to {ship_type} and got {points} points")
                if self.board.city.available_points <= 0:
                    self.game_over = True
                    self.game_over_condition = "end of export points"
            
        for ship in self.board.city.ships:
            if ship.amount == ship.capacity:
                self.board.city.available_crops[ship.crop_type] += ship.amount
                ship.crop_type = None
                ship.amount = 0
                
        for player_name in turn_order:
            if sum(amount for amount in self.board.players[player_name].crops.values()) != 0:
                crops_to_keep = {crop_type : amount for crop_type, amount in self.board.players[player_name].crops.items() if amount > 0}
                player_board = self.board.players[player_name]
                warehouse_spaces = 0
                if player_board.active(Building.BuildingType.LARGE_WAREHOUSE):
                    warehouse_spaces += 2
                if player_board.active(Building.BuildingType.SMALL_WAREHOUSE):
                    warehouse_spaces += 1
                if len(crops_to_keep) <= warehouse_spaces:
                    continue
                
                crops_in_warehouse = []
                while warehouse_spaces > 0:
                    update_board_view(self.board, self.display)
                    crop_type = self.players[player_name].select_crop_to_keep_in_warehouse(crops_to_keep)
                    crops_to_keep.pop(crop_type)
                    warehouse_spaces -= 1
                    crops_in_warehouse.append(crop_type)

                crop_on_the_beach = None
                if len(crops_to_keep) == 1:
                    crop_on_the_beach = list(crops_to_keep.keys())[0]
                    
                elif len(crops_to_keep) > 1:
                    update_board_view(self.board, self.display)
                    crop_on_the_beach = self.players[player_name].select_crop_to_keep_on_the_beach(crops_to_keep)
                if crop_on_the_beach != None:
                    pass
                    # print(f"{player_name} keeps 1 piece of {crop_on_the_beach} on the beach")
                    
                for crop_type, amount in player_board.crops.items():
                    if amount == 0:
                        continue
                    if crop_type == crop_on_the_beach:
                        self.board.city.available_crops[crop_type] += amount - 1
                        player_board.crops[crop_type] = 1
                    elif crop_type not in crops_in_warehouse:
                        self.board.city.available_crops[crop_type] += amount
                        player_board.crops[crop_type] = 0
                        
    def __play_mayor(self, turn_order):
        # print(f"{self.board.city.available_workers} workers to distribute among {len(turn_order)} players")
        for index, player_name in enumerate(turn_order):
            update_board_view(self.board, self.display)
            player_board = self.board.players[player_name]
            new_workers = int(self.board.city.available_workers / len(turn_order))
            if self.board.city.available_workers % len(turn_order) > index :
                new_workers += 1 
            if index == 0:
                new_workers += 1
                self.board.city.total_workers -= 1
            player_board.workers += new_workers
            self._log(f"  {player_name} gets {new_workers} colonist{'s' if new_workers != 1 else ''}")
            # print(f"{player_name} gets {new_workers} workers")
            update_board_view(self.board, self.display)
            (plantations, buildings) = self.players[player_name].assign_workers(copy(player_board.plantations), copy(player_board.buildings), player_board.workers)
            player_board.plantations = plantations
            player_board.buildings = buildings
                    
        empty_buildings = sum(board.empty_building_worker_spaces() for board in self.board.players.values())
        new_workers = max(len(turn_order), empty_buildings)
        if self.board.city.total_workers < new_workers:
            self.game_over = True
            self.game_over_condition = "end of workers"
        else:
            self.board.city.available_workers = new_workers
            self.board.city.total_workers -= new_workers
        
    
    def __play_trader(self, turn_order): 
        market = self.board.city.market
        for index, player_name in enumerate(turn_order):
            update_board_view(self.board, self.display)
            if len(market) == 4:
                break
            player_board = self.board.players[player_name]
            crops_to_sell = [crop_type for crop_type, count in player_board.crops.items() if count > 0]
            if not player_board.active(Building.BuildingType.OFFICE):
                crops_to_sell = [crop_type for crop_type in crops_to_sell if crop_type not in market]
                
            bonus = 0
            if index == 0:
                bonus = 1
            if player_board.active(Building.BuildingType.SMALL_MARKET):
                bonus += 1
            if player_board.active(Building.BuildingType.LARGE_MARKET):
                bonus += 2
            
            crops = {crop_type : Crop(crop_type).price + bonus for crop_type in crops_to_sell}
            if len(crops) != 0:
                selected_crop = self.players[player_name].select_crop_to_sale(crops)
                if selected_crop != None:
                    player_board.crops[selected_crop] -= 1
                    market.append(selected_crop)
                    player_board.money += crops[selected_crop]
                    self._log(f"  {player_name} sells {nice(selected_crop)} for {crops[selected_crop]}")
        
        # print(f"Market length = {len(market)}")
        if len(market) == 4:
            for crop_type in market:
                self.board.city.available_crops[crop_type] +=1
            self.board.city.market = []                    
    
    def __play_builder(self, turn_order):
        for index, player_name in enumerate(turn_order):
            self._builder_turn(turn_order, index, player_name)

    def resume_builder(self, from_index):
        """Finish a Builder phase from turn from_index (AI simulations cloned mid-phase)."""
        selector = self.turn_order[self.selector_index]
        start = self.turn_order.index(selector)
        turn_order = self.turn_order[start:] + self.turn_order[:start]
        for index in range(from_index, len(turn_order)):
            self._builder_turn(turn_order, index, turn_order[index])

    def builder_index(self, player_name):
        """Position of a player in the current Builder phase (0 = the builder)."""
        selector = self.turn_order[self.selector_index]
        return (self.turn_order.index(player_name) - self.turn_order.index(selector)) % len(self.turn_order)

    def _builder_turn(self, turn_order, index, player_name):
        update_board_view(self.board, self.display)
        player_board = self.board.players[player_name]
        
        discount = 0
        if index == 0:
            discount = 1
            
        price_function = lambda building, discount, querries: building.cost - min(querries, building.max_discount) - discount
        active_quarries = player_board.active_quarries()

        temp_buildings = [building for building, count in self.board.city.available_buildings.items() if count > 0]                
        temp_buildings = [building for building in temp_buildings if building.spaces_occupied <= player_board.free_building_spaces()]
        temp_buildings = [building for building in temp_buildings if building not in player_board.buildings]
        temp_buildings = [building for building in temp_buildings if price_function(building, discount, active_quarries) <= player_board.money]
        
        available_buildings = {building : price_function(building, discount, active_quarries) for building in temp_buildings}
        selected_building = self.players[player_name].select_building(available_buildings)
        if selected_building != None:
            self.board.city.available_buildings[selected_building] -= 1
            self.board.players[player_name].money -= available_buildings[selected_building]
            self.board.players[player_name].buildings[selected_building] = 0
            self._log(f"  {player_name} builds {nice(selected_building.type)} for {available_buildings[selected_building]}")
            if player_board.active(Building.BuildingType.UNIVERSITY) and self.board.city.total_workers > 0:
                # the free colonist comes from the supply and joins the player's colonists
                self.board.players[player_name].buildings[selected_building] = 1
                self.board.players[player_name].workers += 1
                self.board.city.total_workers -= 1
            if player_board.free_building_spaces() == 0:
                self.game_over = True
                self.game_over_condition = "end of building spaces"

    def __play_prospector(self, turn_order):
        player_name = turn_order[0]
        self.board.players[player_name].money += 1
        self._log(f"  {player_name} takes 1 doubloon")
    
    def __play_settler(self, turn_order):
        for index, player_name in enumerate(turn_order):
            update_board_view(self.board, self.display)
            player_board = self.board.players[player_name]
            player = self.players[player_name]
            if player_board.occupied_plantation_spaces() >= 12:
                continue
            plantations_to_choose = copy(self.board.city.available_plantations)
            if (index == 0 or player_board.active(Building.BuildingType.CONSTRUCTION_HUT)) and self.board.city.remaining_quarries > 0:
                plantations_to_choose.append(Plantation.PlantationType.QUARRY)
            
            if player_board.active(Building.BuildingType.HACIENDA): 
                if len(self.board.city.plantations_storage) > 0 and player.get_additional_plantation():
                    additional_plantation = self.board.city.plantations_storage[0]
                    # print(f"Adding additional plantation {additional_plantation}")
                    self.board.city.plantations_storage = self.board.city.plantations_storage[1:]
                    self.board.players[player_name].plantations.append(Plantation(additional_plantation))
                    self._log(f"  {player_name} draws {nice(additional_plantation)} (hacienda)")
                    if player_board.occupied_plantation_spaces() >= 12:
                        continue
                
            selected_plantation = self.players[player_name].select_plantation(plantations_to_choose)
            
            if selected_plantation != None:
                if selected_plantation != Plantation.PlantationType.QUARRY:
                    self.board.city.available_plantations.remove(selected_plantation)
                else:
                    self.board.city.remaining_quarries -= 1
                plantation = Plantation(selected_plantation)
                if player_board.active(Building.BuildingType.HOSPICE) and self.board.city.total_workers > 0:
                    if player.activate_plantation(selected_plantation):
                        # the free colonist comes from the supply and joins the player's colonists
                        plantation.active = True
                        player_board.workers += 1
                        self.board.city.total_workers -= 1
                self.board.players[player_name].plantations.append(plantation)
                self._log(f"  {player_name} takes {nice(selected_plantation)}")
        self.__refresh_plantations()

    def __play_craftsman(self, turn_order):
        for index, player_name in enumerate(turn_order):
            update_board_view(self.board, self.display)
            player_board = self.board.players[player_name]
            player = self.players[player_name]
            produced_crops = []
            produced_amounts = []
            for crop_type, volume in player_board.production_potential().items():
                crop_production = min(volume, self.board.city.available_crops[crop_type])
                if crop_type not in player_board.crops:
                    player_board.crops[crop_type] = 0
                if crop_production > 0:
                    # print(f"{player_name} produced {crop_production} of {crop_type}")
                    player_board.crops[crop_type] += crop_production
                    self.board.city.available_crops[crop_type] -= crop_production
                    produced_crops.append(crop_type)
                    produced_amounts.append(f"{crop_production} {nice(crop_type)}")
            if index == 0:
                bonus_selection = [crop for crop in produced_crops if self.board.city.available_crops[crop] > 0]
                if len(bonus_selection) > 0:
                    bonus_crop = player.select_bonus_crop(bonus_selection)
                    # print(f"{player_name} selected {bonus_crop} as his bonus crop")
                    if bonus_crop != None:
                        player_board.crops[bonus_crop] += 1
                        self.board.city.available_crops[bonus_crop] -= 1
                        produced_amounts.append(f"+1 {nice(bonus_crop)} bonus")
            if produced_amounts:
                self._log(f"  {player_name} produces {', '.join(produced_amounts)}")
            if player_board.active(Building.BuildingType.FACTORY):
                extra_money = 0
                if len(produced_crops) == 2:
                    extra_money = 1
                if len(produced_crops) == 3:
                    extra_money = 2
                if len(produced_crops) == 4:
                    extra_money = 3
                if len(produced_crops) == 5:
                    extra_money = 5
                player_board.money += extra_money

def player_gen(player_name):
    """Map a seat name to a player. "Patryk" is human, "AI<level>" is an AI
    of that difficulty (1-5), anything else plays randomly."""
    if player_name == "Patryk":
        return HumanPlayer(player_name)
    if player_name.startswith("AI") and player_name[2:3].isdigit():
        from ai import create_ai
        return create_ai(int(player_name[2]))
    return RandomPlayer()


if __name__ == "__main__":
    import start_screen
    start_screen.run(Game)
