import os
import select
import sys

import pygame
from board import *

PLAYER_BOARD_COLOR = (101, 173, 81)
CITY_BOARD_COLOR = (153, 102, 255)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

CORN = (255, 255, 0)
INDIGO = (10, 38, 219)
SUGAR = (255, 255, 255)
TOBACCO = (39, 130, 36)
COFFEE = (66, 66, 66)
QUARRY = (128, 128, 128)

WORKER = (155, 92, 9)
HIGHLIGHT = (255, 215, 0)
HOVER = (255, 80, 40)
PANEL_COLOR = (40, 30, 70)
BUTTON_COLOR = (230, 225, 200)
BUTTON_DISABLED = (120, 115, 110)

INDIGO_PLANT_COLOR = (109,124,219)
SUGAR_MILL_COLOR = (237, 237, 237)
TOBACCO_STORAGE_COLOR = (137, 193,135)
COFFEE_ROASTER_COLOR = (66, 66, 66)
CITY_BUILDING_COLOR = (221, 218, 197)
LARGE_BUILDING_COLOR = (236, 206, 150)   # the 2-space buildings

MARGIN = 10

_FONTS = {}


def cached_font(name, size, bold=False, italic=False):
    """pygame.font.SysFont is slow; the board is redrawn very often."""
    key = (name, size, bold, italic)
    if key not in _FONTS:
        _FONTS[key] = pygame.font.SysFont(name, size, bold=bold, italic=italic)
    return _FONTS[key]

CROPS = {
    Crop.CropType.CORN: CORN,
    Crop.CropType.INDIGO: INDIGO,
    Crop.CropType.SUGAR: SUGAR,
    Crop.CropType.TOBACCO: TOBACCO,
    Crop.CropType.COFFEE: COFFEE,
}

PLANTATIONS = {
    Plantation.PlantationType.CORN: CORN,
    Plantation.PlantationType.INDIGO: INDIGO,
    Plantation.PlantationType.SUGAR: SUGAR,
    Plantation.PlantationType.TOBACCO: TOBACCO,
    Plantation.PlantationType.COFFEE: COFFEE,
    Plantation.PlantationType.QUARRY: QUARRY,
}

class CityBoard:
    def __init__(self, screen, x, y, width, height):
        self.screen = screen
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.label_font_size = min(20, max(12, self.height // 40))
        self.compact = False  # set when the window is too small: fewer headings, less spacing
        self.reset_hit_areas()

    def reset_hit_areas(self):
        self.role_rects = []         # [(role, rect)]
        self.building_rects = {}     # {building: rect}
        self.plantation_rects = []   # [(index, plantation type, rect)]
        self.quarry_rect = None
        self.bottom = self.y

    def draw(self, city_board, plantation_size, building_size, crop_size):
        self.reset_hit_areas()
        pygame.draw.rect(self.screen, CITY_BOARD_COLOR, (self.x, self.y, self.width, self.height))
        self.plantation_size = plantation_size
        self.crop_size = crop_size

        y = self.__draw_title()

        (x1, y) = self.__draw_label(f"Round: {city_board.round}", self.label_font_size, self.x, y)
        
        status_font_size = 3 * self.label_font_size // 4        
        (x2, y1) = self.__draw_label(f"Arriving workers : {city_board.available_workers}", status_font_size, self.x, y)
        x = max(x2 + MARGIN, self.x + (self.width // 4))
        (x3, y1) = self.__draw_label(f"Remaining workers: {city_board.total_workers}", status_font_size, x, y)
        x = max(x3 + MARGIN, self.x + (2 * self.width // 4))
        (x4, y1) = self.__draw_label(f"Remaining export points: {city_board.available_points}", status_font_size, x, y)
        
        y = y1
        
        (x, y_rp) = self.__draw_remaining_plantations(city_board.plantations_storage, city_board.remaining_quarries, self.x, y, plantation_size)
        x = max(x, self.x + (self.width // 2))
        y_ap = self.__draw_available_plantations(city_board.available_plantations, x, y, plantation_size)
        y = max(y_rp, y_ap)
        
        (x_rc, y_rc) = self.__draw_remaining_crops(city_board.available_crops, self.x, y, crop_size)
        (x_m, y_m) = self.__draw_market(city_board.market, self.x, y_rc, crop_size)

        x = max(x_rc, x_m, self.x + (self.width // 2))
        
        (x, y_s) = self.__draw_ships(city_board.ships, x, y, crop_size)
        y = max(y_m, y_s)
        
        y = self.__draw_buildings(city_board.available_buildings, self.x, y, building_size)

        self.bottom = self.__draw_available_roles(city_board.available_roles, self.x, y)
        
    def __draw_title(self):
        title_font_size = min(30, max(14, self.height // 30))
        font = cached_font('Arial', title_font_size)
        text = font.render("SAN JUAN", True, WHITE)
        rect = text.get_rect()
        rect.centerx = self.x + (self.width // 2)
        rect.top = self.y + MARGIN
        if text.get_width() > self.width - 2 * MARGIN:
            text = pygame.transform.scale(text, (self.width - 2 * MARGIN, text.get_height()))
        
        self.screen.blit(text, rect)
        return self.y + MARGIN + title_font_size + (MARGIN // 2 if self.compact else MARGIN)
    
    def __draw_label(self, label_text, label_size, x, y):
        font = cached_font('Arial', label_size)
        text = font.render(label_text, True, WHITE)
        rect = text.get_rect()
        rect.topleft = (x + MARGIN, y + MARGIN)        
        self.screen.blit(text, rect)        
        gap = MARGIN // 2 if self.compact else MARGIN
        return (x + text.get_width(), y + gap + label_size + gap)
        
    def __draw_remaining_plantations(self, remaining_plantations, remaining_quarries, x, y, plantation_size):
        w, y = self.__draw_label("Remaining plantations:", self.label_font_size, self.x, y)
        
        amount_font_size = 3 * self.plantation_size // 4
        amount_font = cached_font('Arial', amount_font_size)            
        for i, plantation_type in enumerate(Plantation.PlantationType):
            plantation_offset = (self.width - 6 * plantation_size - 2 * MARGIN) // 5
            plantation_offset = MARGIN
            plantation_x = x + MARGIN + i * (plantation_size + plantation_offset)
            plantation = pygame.Surface((plantation_size, plantation_size))
            plantation.fill(PLANTATIONS[plantation_type])
            count = remaining_plantations.count(plantation_type)
            if plantation_type == Plantation.PlantationType.QUARRY:
                count = remaining_quarries
                self.quarry_rect = pygame.Rect(plantation_x, y, plantation_size, plantation_size)
            amount_text = amount_font.render(str(count), True, BLACK)
            rect = amount_text.get_rect()
            rect.center = (plantation_size // 2, plantation_size // 2)
            plantation.blit(amount_text, rect)
            self.screen.blit(plantation, (plantation_x, y))
        
        return (plantation_x +plantation_size + MARGIN, y + self.plantation_size + MARGIN)
        
    def __draw_available_plantations(self, available_plantations, x, y, plantation_size):
        w, y = self.__draw_label("Available plantations:", self.label_font_size, x, y)

        # plantation_offset = max(MARGIN, (self.width - 6 * plantation_size - 2 * MARGIN) // 10)
        plantation_offset = MARGIN
        for i, plantation_type in enumerate(available_plantations):
            plantation_x = x + MARGIN + i * (plantation_size + plantation_offset)
            plantation = pygame.Surface((plantation_size, plantation_size))
            plantation.fill(PLANTATIONS[plantation_type])
            self.screen.blit(plantation, (plantation_x, y))
            self.plantation_rects.append((i, plantation_type, pygame.Rect(plantation_x, y, plantation_size, plantation_size)))
            
        return y + MARGIN + plantation_size
    
    def __draw_market(self, market, x, y, crop_size):
        w, y = self.__draw_label("Market:", self.label_font_size, x, y)

        # crop_offset = min(4 * MARGIN, (self.width - 4 * crop_size - 2 * MARGIN) // 3)
        crop_offset = MARGIN
        crop_x = x + MARGIN
        for i in range(4):
            crop = pygame.Surface((crop_size, crop_size))

            if len(market) <= i:
                crop.set_alpha(128)
            else:
                crop.fill(CROPS[market[i]])
                
            self.screen.blit(crop, (crop_x, y))
            crop_x += crop_size + crop_offset
            
        return (crop_x + crop_size + MARGIN, y + MARGIN + crop_size)
    
    def __draw_ships(self, ships, x, y, crop_size):
        w, y = self.__draw_label("Ships:", self.label_font_size, x, y)
        
        # crop_offset = min(4 * MARGIN, (self.width - 7 * crop_size - 2 * MARGIN) // 8)
        crop_offset = MARGIN
        for ship in ships:
            for i in range(ship.capacity):
                ship_x = x + MARGIN + i * (crop_size + crop_offset)
                crop_surf = pygame.Surface((crop_size, crop_size))
                if i < ship.amount:
                    crop_surf.fill(CROPS[ship.crop_type])
                else:
                    crop_surf.set_alpha(128)
                self.screen.blit(crop_surf, (ship_x, y))
                
            y += crop_size + MARGIN
        
        return (x + crop_size + MARGIN, y)
    
    def __draw_buildings(self, buildings, x, y, building_size):
        (w, y) = self.__draw_label("Available buildings:", self.label_font_size, x, y)
        discount_font_size = int(self.label_font_size * 0.8)
        for i in range(4):
            max_discount = i + 1
            if self.compact:
                y += MARGIN // 2
            else:
                w, y = self.__draw_label(f"Max discount {max_discount}:", discount_font_size, self.x, y)
            for i, building in enumerate({building: buildings[building] for building in buildings.keys() if building.max_discount == max_discount and buildings[building] > 0}):
                amount = buildings[building]
                building_x = x + MARGIN + i * (building_size[0] + MARGIN)
                self.__draw_building(building, amount, building_x, y, building_size)
                self.building_rects[building] = pygame.Rect(building_x, y, building_size[0], building_size[1])
            y += building_size[1] + MARGIN
            
        return y
                    
    def __draw_building(self, building, amount, x, y, building_size):
        building_width = building_size[0]
        building_height = building_size[1]
        text_margin_width = int(building_width * 0.03)
        text_margin_height = int(building_height * 0.03)
        type_font_size = building_size[1] // 4
        price_font_size = building_size[1] // 3
        type_font = cached_font('Arial', type_font_size)
        price_font = cached_font('Arial', price_font_size, bold=True)
        
        building_surf = pygame.Surface(building_size)
        color = WHITE
        if building.type == Building.BuildingType.SMALL_INDIGO_PLANT or building.type == Building.BuildingType.LARGE_INDIGO_PLANT:
            color = INDIGO_PLANT_COLOR
        elif building.type == Building.BuildingType.SMALL_SUGAR_MILL or building.type == Building.BuildingType.LARGE_SUGAR_MILL:
            color = SUGAR_MILL_COLOR
        elif building.type == Building.BuildingType.TOBACCO_STORAGE:
            color = TOBACCO_STORAGE_COLOR
        elif building.type == Building.BuildingType.COFFEE_ROASTER:
            color = COFFEE_ROASTER_COLOR
        elif building.spaces_occupied > 1:
            color = LARGE_BUILDING_COLOR
        else:
            color = CITY_BUILDING_COLOR
        building_surf.fill(color)
        
        text_to_write = str(building.type).replace('_', ' ')
        #print all words but the last in line 1                
        line_1_text = text_to_write.split(' ')[:-1]
        line_2_text = text_to_write.split(' ')[-1:]
        line_1 = type_font.render(' '.join(line_1_text), True, BLACK)
        if line_1.get_width() > building_width - 2 * text_margin_width:
            #scale down the line
            line_1 = pygame.transform.scale(line_1, (building_width - 2 * text_margin_width, line_1.get_height()))                        
        building_surf.blit(line_1, (text_margin_width, text_margin_height))
        if len(line_2_text) > 0:
            line_2 = type_font.render(line_2_text[0], True, BLACK)
            building_surf.blit(line_2, (text_margin_width, 2 * text_margin_height + type_font_size))
        
        price_text = price_font.render(str(building.cost), True, BLACK)
        amount_text = price_font.render(f"({amount})", True, BLACK)
        building_surf.blit(price_text, (text_margin_width, building_height - price_text.get_height() - text_margin_height))
        building_surf.blit(amount_text, (building_width - amount_text.get_width() - text_margin_width, building_height - amount_text.get_height() - text_margin_height))
        
        self.screen.blit(building_surf, (x, y))
        
    def __draw_remaining_crops(self, remaining_crops, x, y, crop_size):
        w, y = self.__draw_label("Remaining crops:", self.label_font_size, x, y)
        
        font = cached_font('Arial', 2 * crop_size // 3)
        crop_x = x + MARGIN
        for crop_type, amount in remaining_crops.items():
            crop_surf = pygame.Surface((crop_size, crop_size))
            crop_surf.fill(CROPS[crop_type])
            amount_text = font.render(str(amount), True, BLACK)
            
            text_margin_x = (self.crop_size - amount_text.get_width()) // 2
            text_margin_y = (self.crop_size - amount_text.get_height()) // 2
            crop_surf.blit(amount_text, (text_margin_x, text_margin_y))

            self.screen.blit(crop_surf, (crop_x, y))            
            crop_x += crop_size + MARGIN
            
        return (crop_x + crop_size + MARGIN, y + crop_size + MARGIN)

    def __draw_available_roles(self, available_roles, x, y):
        w, y = self.__draw_label("Available roles:", self.label_font_size, x, y)
        role_width = (self.width - 2 * MARGIN) // 10
        role_height = role_width // 3
        
        role_x = x + MARGIN
        
        for role in available_roles:
            role_surface = pygame.Surface((role_width, role_height))
            role_surface.fill(WHITE)
            role_font_size = 2 * role_height // 5
            role_font = cached_font('Arial', role_font_size)
            label = str(role.type) + (f" +{role.coins}" if role.coins else "")
            text = role_font.render(label, True, BLACK)
            while text.get_width() > role_width - 6 and role_font_size > 7:
                role_font_size -= 1
                role_font = cached_font('Arial', role_font_size)
                text = role_font.render(label, True, BLACK)
            rect = text.get_rect()
            rect.centerx = role_width // 2
            rect.centery = role_height // 2
            role_surface.blit(text, rect)
            
            self.screen.blit(role_surface, (role_x, y))
            self.role_rects.append((role, pygame.Rect(role_x, y, role_width, role_height)))
            role_x += role_width + MARGIN

        return y + role_height + MARGIN

class PlayerBoard:
    def __init__(self, screen, name, x, y, width, height):
        self.screen = screen
        self.name = name
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
        self.name_font_size = min(20, self.height // 10)
        self.plantations_width = self.width // 4
        self.buildings_width = self.width // 2
        self.resources_width = self.width // 4
        
        self.plantation_size = 0
        self.building_size = (0, 0)
        self.worker_radius = 0
        self.crop_size = 0
        self.plantation_rects = []   # [(plantation, rect)]
        self.building_rects = {}     # {building: rect}
        self.placements = {}         # {building: [(column, row)]} kept stable between redraws

    def draw(self, player_board, highlight=False):
        self.plantation_rects = []
        self.building_rects = {}
        pygame.draw.rect(self.screen, PLAYER_BOARD_COLOR, self.rect)
        pygame.draw.rect(self.screen, BLACK, self.rect, 1)
        if highlight:
            pygame.draw.rect(self.screen, HIGHLIGHT, self.rect, 4)
        
        player_text = self.name
        if player_board.governor:
            player_text += "*"
        if player_board.selected_role != None:
            player_text += f" : {player_board.selected_role.type}"
        font = cached_font('Arial', self.name_font_size)

        text = font.render(f"{player_text}", True, WHITE)
        limit = self.plantations_width - MARGIN
        size = self.name_font_size
        while text.get_width() > limit and size > 9:  # long names must not run into the buildings
            size -= 1
            text = cached_font('Arial', size).render(f"{player_text}", True, WHITE)

        self.screen.blit(text, (self.x + MARGIN, self.y + MARGIN))
        self.__draw_plantations(player_board.plantations)
        self.__draw_buildings(player_board.buildings)
        self.__draw_resources(player_board)

    def __draw_plantations(self, plantations):
        plantations_height = self.height - MARGIN - self.name_font_size - MARGIN
        plantations_y = self.y + MARGIN + self.name_font_size + MARGIN
        self.plantation_size = (plantations_height - (3 * MARGIN)) // 3
        self.plantation_size = min(self.plantation_size, (self.plantations_width - 5 * MARGIN) // 4)
        self.worker_radius = self.plantation_size // 5
        plantations_offset = (self.plantations_width - 4 * self.plantation_size - 2 * MARGIN) // 3
        for i in range(4):
            x = self.x + MARGIN + i * (self.plantation_size + MARGIN)
            for j in range(3):
                y = plantations_y + j * (self.plantation_size + min(plantations_offset, MARGIN))
                surf = pygame.Surface((self.plantation_size, self.plantation_size))
                if 4 * j + i < len(plantations):
                    plantation  = plantations[4 * j + i]
                    color = PLANTATIONS[plantation.type]
                    surf.fill(color)
                    if plantation.active:
                        worker_center = (3 * (self.plantation_size // 4), 3 * (self.plantation_size // 4))
                        pygame.draw.circle(surf, WORKER, worker_center, self.worker_radius)
                    self.plantation_rects.append((plantation, pygame.Rect(x, y, self.plantation_size, self.plantation_size)))
                else:
                    surf.fill(WHITE)
                    surf.set_alpha(128)
                    
                self.screen.blit(surf, (x, y))
    
    # the city has 4 columns x 3 rows of building spaces; a large building
    # (spaces_occupied == 2) takes two neighbouring spaces, normally one above the other
    GRID_COLUMNS, GRID_ROWS = 4, 3

    def __pair_slots(self, free):
        """Candidate positions for a 2-space building: vertical pairs (right
        columns first, like on the printed board), then horizontal pairs."""
        for column in reversed(range(self.GRID_COLUMNS)):
            for row in range(self.GRID_ROWS - 1):
                if (column, row) in free and (column, row + 1) in free:
                    return [(column, row), (column, row + 1)]
        for row in range(self.GRID_ROWS):
            for column in range(self.GRID_COLUMNS - 1):
                if (column, row) in free and (column + 1, row) in free:
                    return [(column, row), (column + 1, row)]
        return None

    def __place(self, building, free):
        if building.spaces_occupied >= 2:
            return self.__pair_slots(free)
        for row in range(self.GRID_ROWS):
            for column in range(self.GRID_COLUMNS):
                if (column, row) in free:
                    return [(column, row)]
        return None

    def __layout(self, buildings):
        """Keep every building where it was first drawn; re-pack (large ones
        first) only when a new building would not fit otherwise."""
        cells = {(c, r) for c in range(self.GRID_COLUMNS) for r in range(self.GRID_ROWS)}
        self.placements = {b: slots for b, slots in self.placements.items() if b in buildings}
        for building in buildings:
            if building in self.placements:
                continue
            free = cells - {slot for slots in self.placements.values() for slot in slots}
            slots = self.__place(building, free)
            if slots is None:
                self.placements = {}
                for b in sorted(buildings, key=lambda b: -b.spaces_occupied):
                    free = cells - {slot for slots in self.placements.values() for slot in slots}
                    slots = self.__place(b, free)
                    if slots is not None:
                        self.placements[b] = slots
                break
            self.placements[building] = slots
        return self.placements

    def __draw_buildings(self, buildings):
        building_height = (self.height - 4 * MARGIN) // 3
        building_width = (self.buildings_width - (5 * MARGIN)) // 4
        building_height = min(building_height, building_width // 2)
        building_width = min(2 * building_height, building_width)
        self.building_size = (building_width, building_height)
        building_offset_x = (self.buildings_width - (4 * building_width) - (2 * MARGIN)) // 3
        building_offset_y = (self.height - 3 * building_height - 2 * MARGIN) // 2
        building_offset_y = min(building_offset_y, 3 * MARGIN)
        text_margin_width = int(building_width * 0.03)
        text_margin_height = int(building_height * 0.03)
        building_name_font_size = building_height//4
        building_name_font = cached_font('Arial', building_name_font_size)
        building_value_font_size = building_height//3
        building_value_font = cached_font('Arial', building_value_font_size, bold=True)

        def slot_rect(column, row):
            x = self.plantations_width + MARGIN + column * (building_width + building_offset_x)
            y = self.y + MARGIN + row * (building_height + building_offset_y)
            return pygame.Rect(x, y, building_width, building_height)

        # empty spaces
        for column in range(self.GRID_COLUMNS):
            for row in range(self.GRID_ROWS):
                surf = pygame.Surface(self.building_size)
                surf.fill(WHITE)
                surf.set_alpha(128)
                self.screen.blit(surf, slot_rect(column, row))

        for building, slots in self.__layout(buildings).items():
            workers = buildings[building]
            rect = slot_rect(*slots[0])
            for slot in slots[1:]:
                rect = rect.union(slot_rect(*slot))
            self.building_rects[building] = rect
            large = len(slots) > 1
            width, height = rect.size

            if building.type == Building.BuildingType.SMALL_INDIGO_PLANT or building.type == Building.BuildingType.LARGE_INDIGO_PLANT:
                color = INDIGO_PLANT_COLOR
            elif building.type == Building.BuildingType.SMALL_SUGAR_MILL or building.type == Building.BuildingType.LARGE_SUGAR_MILL:
                color = SUGAR_MILL_COLOR
            elif building.type == Building.BuildingType.TOBACCO_STORAGE:
                color = TOBACCO_STORAGE_COLOR
            elif building.type == Building.BuildingType.COFFEE_ROASTER:
                color = COFFEE_ROASTER_COLOR
            elif large:
                color = LARGE_BUILDING_COLOR
            else:
                color = CITY_BUILDING_COLOR
            surf = pygame.Surface(rect.size)
            surf.fill(color)
            if large:
                pygame.draw.rect(surf, BLACK, surf.get_rect(), 2)

            worker_y = height - building_height // 4
            for worker in range(building.max_workers):
                worker_center_x = MARGIN + (building_width // 4) * (worker)
                if worker < workers:
                    pygame.draw.circle(surf, WORKER, (worker_center_x, worker_y), self.worker_radius)
                else:  # empty worker slot
                    pygame.draw.circle(surf, BLACK, (worker_center_x, worker_y), self.worker_radius, 1)

            text_to_write = str(building.type).replace('_', ' ')
            words = text_to_write.split(' ')
            lines = [' '.join(words[:-1]), words[-1]] if len(words) > 1 else words
            line_y = text_margin_height
            for line in lines:
                if not line:
                    continue
                text = building_name_font.render(line, True, BLACK)
                if text.get_width() > width - 2 * text_margin_width:
                    text = pygame.transform.scale(text, (width - 2 * text_margin_width, text.get_height()))
                surf.blit(text, (text_margin_width, line_y))
                line_y += text_margin_height + building_name_font_size
            if large:
                note = cached_font('Arial', max(8, building_name_font_size - 1), italic=True).render("2 spaces", True, BLACK)
                surf.blit(note, (text_margin_width, line_y + text_margin_height))

            points_text = building_value_font.render(str(building.points), True, BLACK)
            surf.blit(points_text, (width - points_text.get_width() - text_margin_width, height - points_text.get_height() - text_margin_height))
            self.screen.blit(surf, rect)

    def __draw_resources(self, player_board):
        self.crop_size = self.plantation_size * 2 // 3
        resources_x = self.x + self.plantations_width + self.buildings_width + MARGIN
        crop_font_size = 3 * self.crop_size // 4
        crops_font = cached_font('Arial', crop_font_size)
        stats_font_size = 3 * crop_font_size // 4
        stats_font = cached_font('Arial', stats_font_size)
        crops_text = stats_font.render("Crops:", True, BLACK)
        self.screen.blit(crops_text, (resources_x, self.y + MARGIN))
        for i, crop_type in enumerate(player_board.crops):
            crop_surf = pygame.Surface((self.crop_size, self.crop_size))
            color = CROPS[crop_type]
            crop_surf.fill(color)
            amount = player_board.crops[crop_type]
            amount_text = crops_font.render(str(amount), True, BLACK)
            text_margin_x = (self.crop_size - amount_text.get_width()) // 2
            text_margin_y = (self.crop_size - amount_text.get_height()) // 2
            crop_surf.blit(amount_text, (text_margin_x, text_margin_y))
            self.screen.blit(crop_surf, (resources_x + i * (self.crop_size + MARGIN), self.y + MARGIN + stats_font_size + MARGIN))
        
        unemployed_workers_text = stats_font.render(f"Unemployed workers: {player_board.unemployed_workers()}", True, BLACK)
        coins_text = stats_font.render(f"Coins: {player_board.money}", True, BLACK)
        export_points_text = stats_font.render(f"Export points: {player_board.export_points}", True, BLACK)
        total_points_text = stats_font.render(f"Total points: {player_board.score()}", True, BLACK)
        
        #print remaining stats:
        self.screen.blit(unemployed_workers_text, (resources_x, self.y + 3 * MARGIN + stats_font_size + self.crop_size))
        self.screen.blit(coins_text, (resources_x, self.y + 4 * MARGIN + self.crop_size + stats_font_size + stats_font.get_height()))
        self.screen.blit(export_points_text, (resources_x, self.y + 5 * MARGIN + self.crop_size + stats_font_size + 2 * stats_font.get_height()))
        self.screen.blit(total_points_text, (resources_x, self.y + 6 * MARGIN + self.crop_size + stats_font_size + 3 * stats_font.get_height()))
    
def window_size():
    """90% x 85% of the desktop (not of the current window)."""
    try:
        width, height = pygame.display.get_desktop_sizes()[0]
    except (AttributeError, IndexError, pygame.error):
        width, height = 0, 0
    if width < 800 or height < 600:
        width, height = 1422, 847
    return (int(width * 0.9), int(height * 0.88))


BT = Building.BuildingType
NEEDS_COLONIST = "Works only while a colonist is on it."
BUILDING_INFO = {
    BT.SMALL_INDIGO_PLANT: "Production: with a colonist, turns the crop of 1 occupied indigo plantation into indigo in the craftsman phase.",
    BT.LARGE_INDIGO_PLANT: "Production: up to 3 colonists, each turns the crop of 1 occupied indigo plantation into indigo.",
    BT.SMALL_SUGAR_MILL: "Production: with a colonist, turns the crop of 1 occupied sugar plantation into sugar in the craftsman phase.",
    BT.LARGE_SUGAR_MILL: "Production: up to 3 colonists, each turns the crop of 1 occupied sugar plantation into sugar.",
    BT.TOBACCO_STORAGE: "Production: up to 3 colonists, each turns the crop of 1 occupied tobacco plantation into tobacco.",
    BT.COFFEE_ROASTER: "Production: up to 2 colonists, each turns the crop of 1 occupied coffee plantation into coffee.",
    BT.SMALL_MARKET: "Trader phase: +1 doubloon when you sell a good. " + NEEDS_COLONIST,
    BT.LARGE_MARKET: "Trader phase: +2 doubloons when you sell a good. " + NEEDS_COLONIST,
    BT.HACIENDA: "Settler phase: you may first take an extra plantation from the face-down stack. " + NEEDS_COLONIST,
    BT.CONSTRUCTION_HUT: "Settler phase: you may take a quarry instead of a plantation, even without the settler privilege. " + NEEDS_COLONIST,
    BT.SMALL_WAREHOUSE: "Captain phase: at the end you keep all goods of 1 kind (plus 1 single good as usual). " + NEEDS_COLONIST,
    BT.LARGE_WAREHOUSE: "Captain phase: at the end you keep all goods of 2 kinds (plus 1 single good as usual). " + NEEDS_COLONIST,
    BT.HOSPICE: "Settler phase: the plantation or quarry you take comes with a free colonist. " + NEEDS_COLONIST,
    BT.OFFICE: "Trader phase: you may sell a kind of good that is already in the trading house. " + NEEDS_COLONIST,
    BT.FACTORY: "Craftsman phase: earn doubloons for producing several kinds of goods: 2 kinds = 1, 3 = 2, 4 = 3, 5 = 5. " + NEEDS_COLONIST,
    BT.UNIVERSITY: "Builder phase: every building you build afterwards comes with a free colonist. " + NEEDS_COLONIST,
    BT.HARBOR: "Captain phase: +1 victory point every time you load goods onto a ship. " + NEEDS_COLONIST,
    BT.WHARF: "Captain phase: once per phase you may ship all goods of one kind on your own private ship, even if no cargo ship has room. " + NEEDS_COLONIST,
    BT.GUILD_HALL: "End of game: +1 VP for each small production building and +2 VP for each large production building you own. Counts only if a colonist is on it when the game ends.",
    BT.RESIDENCE: "End of game: +4 VP with up to 9 plantations/quarries, +5 with 10, +6 with 11, +7 with 12. Counts only if a colonist is on it when the game ends.",
    BT.FORTRESS: "End of game: +1 VP for every 3 colonists on your board (including unemployed ones in San Juan). Counts only if a colonist is on it when the game ends.",
    BT.CUSTOMS_HOUSE: "End of game: +1 VP for every 4 VP you earned by shipping goods. Counts only if a colonist is on it when the game ends.",
    BT.CITY_HALL: "End of game: +1 VP for each non-production (violet) building you own, including this one. Counts only if a colonist is on it when the game ends.",
}


def building_tooltip(building):
    name = str(building.type).replace("_", " ").title()
    details = f"Cost {building.cost} doubloons  |  {building.points} VP  |  "
    details += f"{building.max_workers} colonist" + ("s" if building.max_workers > 1 else "")
    if building.spaces_occupied > 1:
        details += f"  |  takes {building.spaces_occupied} city spaces"
    details += f"  |  quarry discount up to {building.max_discount}"
    return name, details, BUILDING_INFO.get(building.type, "")


ROLE_INFO = {
    "SETTLER": ("Everyone takes one plantation tile from the face-up row, in turn order.",
                "You may take a quarry instead of a plantation."),
    "MAYOR": ("The colonists from the colonist ship are shared out, then everyone rearranges "
              "their colonists on plantations and buildings.",
              "You get 1 extra colonist from the supply."),
    "BUILDER": ("Everyone may buy one building, paying its cost minus active quarries.",
                "Your building costs 1 doubloon less."),
    "CRAFTSMAN": ("Everyone produces goods: each crop needs manned plantations and, except corn, "
                  "a manned production building.",
                  "You take 1 extra good of a kind you produced."),
    "TRADER": ("Everyone may sell one good to the trading house (4 places, no duplicates "
               "without an Office). Price: corn 0, indigo 1, sugar 2, tobacco 3, coffee 4.",
               "You get 1 doubloon extra for your sale."),
    "CAPTAIN": ("Everyone must load goods onto the cargo ships for 1 VP per good, until nobody can "
                "load any more. Afterwards everyone keeps only 1 good (more with warehouses); "
                "the rest spoils.",
                "You get 1 extra VP when you load."),
    "PROSPECTOR": ("No action for the other players.",
                   "You take 1 doubloon from the bank."),
}


def role_tooltip(role):
    name = str(role.type).replace("_", " ").title()
    action, privilege = ROLE_INFO.get(str(role.type), ("", ""))
    if role.coins:
        details = f"+{role.coins} doubloon{'s' if role.coins > 1 else ''} lying on it: you get them when you take this role"
    else:
        details = "No doubloons on it yet (unchosen roles gain 1 each round)"
    return name, details, f"{action} Privilege: {privilege}"


class GameScreen:
    def __init__(self, player_names):
        pygame.init()
        # A normal window (not fullscreen) so the terminal stays visible.
        self.screen = pygame.display.set_mode(window_size())
        pygame.display.set_caption("Puerto Rico")

        self.width = self.screen.get_width()
        self.height = self.screen.get_height()
        self.last_board = None
        self.active_name = None
        self.fonts = {}
        self.log = []            # [(text, kind)] kind: "round", "role" or "action"
        self.announce_delay = 0.0
        self.banner = None       # (title, subtitle, start_ms) of the round announcement
        self.banner_duration = 3000

        # prompts and the move log get their own strip at the bottom, so they never cover the board
        self.panel_height = max(130, self.height // 6)
        self.board_height = self.height - self.panel_height
        self.panel_rect = pygame.Rect(MARGIN, self.board_height + MARGIN // 2,
                                      self.width - 2 * MARGIN, self.panel_height - MARGIN)

        # the game log gets a column on the right hand side of the boards
        self.log_width = max(220, self.width // 6)
        self.boards_width = self.width - self.log_width
        self.log_rect = pygame.Rect(self.boards_width + MARGIN // 2, MARGIN // 2,
                                    self.log_width - MARGIN, self.board_height - MARGIN)

        self.player_boards = {}
        for i, name in enumerate(player_names):
            height = self.board_height // len(player_names)
            y = height * i
            self.player_boards[name] = PlayerBoard(self.screen, name, 0, y, self.boards_width // 2, height)

        half = self.boards_width // 2
        self.city = CityBoard(self.screen, half, 0, self.boards_width - half, self.board_height)
        self.city_scale = 1.0

    def close(self):
        pygame.quit()

    def render(self, board):
        """Draw the whole board to the back buffer (without showing it)."""
        self.last_board = board
        self.screen.fill(BLACK)
        for name, player_board in board.players.items():
            self.player_boards[name].draw(player_board, highlight=(name == self.active_name))

        plantation_size = list(self.player_boards.values())[0].plantation_size
        crop_size = list(self.player_boards.values())[0].crop_size
        building_size = list(self.player_boards.values())[0].building_size

        # shrink the city drawing until it fits above the prompt panel
        self.screen.set_clip(pygame.Rect(0, 0, self.boards_width, self.board_height))
        for _ in range(16):
            scale = self.city_scale
            self.city.draw(board.city, max(8, int(plantation_size * scale)),
                           (max(30, int(building_size[0] * scale)), max(15, int(building_size[1] * scale))),
                           max(8, int(crop_size * scale)))
            if self.city.bottom <= self.board_height:
                break
            if scale < 0.75 and not self.city.compact:
                self.city.compact = True
                self.city_scale = 1.0
            elif scale > 0.35:
                self.city_scale *= 0.92
            else:
                break
        self.screen.set_clip(None)
        self.__draw_log()
        if self.active_name is None:
            self.__draw_status()

    def hovered_building(self, position):
        for view in list(self.player_boards.values()) + [self.city]:
            for building, rect in view.building_rects.items():
                if rect.collidepoint(position):
                    return building
        return None

    def hovered_info(self, position):
        """Tooltip text (title, details, description) for whatever is under the mouse."""
        building = self.hovered_building(position)
        if building is not None:
            return building_tooltip(building)
        for role, rect in self.city.role_rects:
            if rect.collidepoint(position):
                return role_tooltip(role)
        return None

    def draw_tooltip(self):
        """Explain the building or role under the mouse cursor."""
        if not pygame.mouse.get_focused():
            return
        position = pygame.mouse.get_pos()
        info = self.hovered_info(position)
        if info is None:
            return
        title, details, text = info
        width = 380
        lines = [(self.font(17, True), title, HIGHLIGHT)]
        for paragraph, font in ((details, self.font(13)), (text, self.font(15))):
            current = ""
            for word in paragraph.split(" "):
                candidate = (current + " " + word).strip()
                if font.size(candidate)[0] > width - 2 * MARGIN and current:
                    lines.append((font, current, WHITE))
                    current = word
                else:
                    current = candidate
            if current:
                lines.append((font, current, WHITE))
        height = sum(font.get_linesize() for font, _, _ in lines) + 2 * MARGIN + 4
        box = pygame.Rect(position[0] + 16, position[1] + 16, width, height)
        if box.right > self.width:
            box.right = position[0] - 8
        if box.bottom > self.height or box.bottom > self.board_height and position[1] < self.board_height:
            # open upwards, so the tooltip doesn't cover the prompt strip at the bottom
            box.bottom = position[1] - 8
        box.clamp_ip(self.screen.get_rect())
        pygame.draw.rect(self.screen, (20, 20, 30), box, border_radius=6)
        pygame.draw.rect(self.screen, HIGHLIGHT, box, 2, border_radius=6)
        y = box.top + MARGIN
        for font, line, color in lines:
            self.screen.blit(font.render(line, True, color), (box.left + MARGIN, y))
            y += font.get_linesize()

    def __wrap(self, text, font, width):
        lines, current = [], ""
        indent = text[:len(text) - len(text.lstrip())]
        for word in text.split():
            candidate = (current + " " + word) if current else indent + word
            if font.size(candidate)[0] > width and current:
                lines.append(current)
                current = indent + "  " + word
            else:
                current = candidate
        lines.append(current)
        return lines

    def __draw_log(self):
        """The game log column on the right: newest entries at the bottom."""
        panel = self.log_rect
        pygame.draw.rect(self.screen, PANEL_COLOR, panel, border_radius=8)
        title = self.font(18, True).render("Game log", True, HIGHLIGHT)
        self.screen.blit(title, (panel.left + MARGIN, panel.top + MARGIN // 2))
        top = panel.top + MARGIN // 2 + title.get_height() + 4
        pygame.draw.line(self.screen, HIGHLIGHT, (panel.left + MARGIN, top), (panel.right - MARGIN, top))
        top += 4

        styles = {"round": (self.font(15, True), HIGHLIGHT),
                  "role": (self.font(14, True), WHITE),
                  "action": (self.font(13), (200, 200, 200))}
        width = panel.width - 2 * MARGIN
        y = panel.bottom - MARGIN // 2
        for text, kind in reversed(self.log):
            font, color = styles[kind]
            lines = self.__wrap(text, font, width)
            height = font.get_linesize() * len(lines) + (6 if kind == "round" else 0)
            if y - height < top:
                break
            y -= height
            line_y = y + (6 if kind == "round" else 0)
            for line in lines:
                self.screen.blit(font.render(line, True, color), (panel.left + MARGIN, line_y))
                line_y += font.get_linesize()

    def __draw_status(self):
        """While nobody is asked anything, the bottom strip shows the latest moves."""
        panel = self.panel_rect
        pygame.draw.rect(self.screen, PANEL_COLOR, panel, border_radius=8)
        font = self.font(16)
        lines = max(1, (panel.height - 2 * MARGIN) // font.get_linesize())
        y = panel.top + MARGIN
        for text, kind in self.log[-lines:]:
            color = HIGHLIGHT if kind == "round" else WHITE
            self.screen.blit(font.render(text.strip(), True, color), (panel.left + MARGIN, y))
            y += font.get_linesize()

    def __draw_banner(self):
        """Round announcement in the middle of the boards, fading out after 3 seconds."""
        if self.banner is None:
            return
        title, subtitle, start = self.banner
        elapsed = pygame.time.get_ticks() - start
        if elapsed >= self.banner_duration:
            self.banner = None
            return
        fade = min(1.0, (self.banner_duration - elapsed) / 500)  # fade out in the last half second
        big, small = self.font(48, True), self.font(22)
        text1 = big.render(title, True, HIGHLIGHT)
        text2 = small.render(subtitle, True, WHITE)
        box = pygame.Rect(0, 0, max(text1.get_width(), text2.get_width()) + 6 * MARGIN,
                          text1.get_height() + text2.get_height() + 3 * MARGIN)
        box.center = (self.boards_width // 2, self.board_height // 2)
        surface = pygame.Surface(box.size, pygame.SRCALPHA)
        pygame.draw.rect(surface, (15, 15, 25, 255), surface.get_rect(), border_radius=12)
        pygame.draw.rect(surface, HIGHLIGHT, surface.get_rect(), 3, border_radius=12)
        surface.blit(text1, ((box.width - text1.get_width()) // 2, MARGIN))
        surface.blit(text2, ((box.width - text2.get_width()) // 2, MARGIN + text1.get_height() + MARGIN // 2))
        surface.set_alpha(int(255 * fade))
        self.screen.blit(surface, box)

    def present(self):
        """Show the frame. The round banner goes on last so it is on top of
        everything (prompts, highlights, tooltips)."""
        self.__draw_banner()
        pygame.display.flip()

    def new_round(self, number, governor):
        self.log.append((f"Round {number} - governor {governor}", "round"))
        self.log = self.log[-300:]
        self.banner = (f"Round {number}", f"Governor: {governor}", pygame.time.get_ticks())
        if self.last_board is not None:
            self.draw(self.last_board)

    def announce(self, message, pause=True, role=False):
        """Add a line to the game log and give the viewer a moment to see it."""
        kind = "role" if role else "action"
        if message.startswith("Game over"):
            kind = "round"
        self.log.append((message, kind))
        self.log = self.log[-300:]
        if self.last_board is not None:
            self.draw(self.last_board)
        if pause and self.announce_delay > 0:
            end = pygame.time.get_ticks() + int(self.announce_delay * 1000)
            while pygame.time.get_ticks() < end:
                self.pump()
                pygame.time.wait(20)

    def draw(self, board):
        self.render(board)
        self.draw_tooltip()
        self.present()
        self.pump()

    # -- mouse interaction -------------------------------------------------

    def font(self, size, bold=False):
        key = (size, bold)
        if key not in self.fonts:
            self.fonts[key] = cached_font('Arial', size, bold=bold)
        return self.fonts[key]

    def ask(self, player_name, message, buttons=(), targets=None, badges=None):
        """Show a prompt and wait for a mouse click.

        buttons: [(label, value)] or [(label, value, enabled)] shown in the prompt panel
        targets: function(screen) -> [(rect, value)] clickable areas on the board
        badges:  function(screen) -> [(rect, text)] small labels drawn on the board
        Returns ("button", value, mouse_button) or ("target", value, mouse_button).
        """
        self.active_name = player_name
        clock = pygame.time.Clock()
        try:
            while True:
                self.render(self.last_board)
                target_list = targets(self) if targets else []
                mouse = pygame.mouse.get_pos()
                for rect, _ in target_list:
                    hover = rect.collidepoint(mouse)
                    pygame.draw.rect(self.screen, HOVER if hover else HIGHLIGHT, rect.inflate(6, 6), 4 if hover else 3)
                for rect, text in (badges(self) if badges else []):
                    label = self.font(14, True).render(text, True, BLACK)
                    box = label.get_rect()
                    box.topright = (rect.right + 4, rect.top - 6)
                    pygame.draw.rect(self.screen, HIGHLIGHT, box.inflate(6, 2))
                    self.screen.blit(label, box)
                button_rects = self.__draw_panel(player_name, message, buttons, mouse)
                self.current_choices = (button_rects, target_list)  # what can be clicked right now
                self.draw_tooltip()
                self.present()

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.close()
                        raise SystemExit("Window closed - game aborted.")
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button in (1, 3):
                        for rect, value, enabled in button_rects:
                            if enabled and rect.collidepoint(event.pos):
                                return ("button", value, event.button)
                        for rect, value in target_list:
                            if rect.collidepoint(event.pos):
                                return ("target", value, event.button)
                clock.tick(30)
        finally:
            self.active_name = None

    def __draw_panel(self, player_name, message, buttons, mouse):
        panel = self.panel_rect
        pygame.draw.rect(self.screen, PANEL_COLOR, panel, border_radius=8)
        pygame.draw.rect(self.screen, HIGHLIGHT, panel, 2, border_radius=8)

        y = panel.top + MARGIN
        heading = f"{player_name}, your move" if player_name else "Game over"
        title = self.font(20, True).render(heading, True, HIGHLIGHT)
        self.screen.blit(title, (panel.left + MARGIN, y))
        y += title.get_height() + 4

        font = self.font(17)
        for line in message.split("\n"):
            words, current = line.split(" "), ""
            for word in words:
                candidate = (current + " " + word).strip()
                if font.size(candidate)[0] > panel.width - 2 * MARGIN and current:
                    self.screen.blit(font.render(current, True, WHITE), (panel.left + MARGIN, y))
                    y += font.get_linesize()
                    current = word
                else:
                    current = candidate
            self.screen.blit(font.render(current, True, WHITE), (panel.left + MARGIN, y))
            y += font.get_linesize()
        y += MARGIN // 2

        button_font = self.font(16, True)
        rects = []
        x = panel.left + MARGIN
        for button in buttons:
            label, value = button[0], button[1]
            enabled = button[2] if len(button) > 2 else True
            text = button_font.render(label, True, BLACK)
            rect = pygame.Rect(x, y, text.get_width() + 20, text.get_height() + 12)
            if rect.right > panel.right - MARGIN and x > panel.left + MARGIN:
                x = panel.left + MARGIN
                y += rect.height + 6
                rect.topleft = (x, y)
            color = BUTTON_COLOR if enabled else BUTTON_DISABLED
            pygame.draw.rect(self.screen, color, rect, border_radius=6)
            if enabled and rect.collidepoint(mouse):
                pygame.draw.rect(self.screen, HOVER, rect, 3, border_radius=6)
            self.screen.blit(text, (rect.left + 10, rect.top + 6))
            rects.append((rect, value, enabled))
            x = rect.right + 8
        return rects

    def pump(self):
        """Process window events so the window stays responsive."""
        if self.banner is not None and self.last_board is not None:
            # keep the round banner animating (and remove it once its time is up)
            now = pygame.time.get_ticks()
            if now - getattr(self, "_last_banner_frame", 0) >= 40:
                self._last_banner_frame = now
                self.render(self.last_board)
                self.draw_tooltip()
                self.present()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.close()
                raise SystemExit("Window closed - game aborted.")
            if event.type in (pygame.WINDOWEXPOSED, pygame.VIDEOEXPOSE, pygame.MOUSEMOTION) and self.last_board is not None:
                self.render(self.last_board)
                self.draw_tooltip()
                self.present()

    def input(self, prompt=""):
        """Drop-in replacement for input() that keeps the window alive while
        waiting for the player to type in the terminal."""
        if os.name == "nt" or not sys.stdin.isatty():
            return input(prompt)
        print(prompt, end="", flush=True)
        while True:
            self.pump()
            ready, _, _ = select.select([sys.stdin], [], [], 0.05)
            if ready:
                line = sys.stdin.readline()
                if line == "":
                    raise EOFError
                return line.rstrip("\n")
