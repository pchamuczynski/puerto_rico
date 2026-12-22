#!/bin/python3

from enum import Enum
import pygame
import board

MARGIN = 10

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

all_sprites = pygame.sprite.Group()

class CropSymbol:
    def __init__(self, dimensions):
        self.COLOR_EMPTY = (255, 255, 255)
        self.surf = pygame.Surface(dimensions, flags=pygame.SCALED)
        self.surf.fill(self.COLOR_EMPTY)
        self.rect = self.surf.get_rect()
    
class ResourceSymbol:
    def __init__(self, dimensions):
        self.COLOR_EMPTY = (255, 255, 255)
        self.surf = pygame.Surface(dimensions, flags=pygame.SCALED)
        self.surf.fill(self.COLOR_EMPTY)
        self.rect = self.surf.get_rect()
    

class PlantationField:
    def __init__(self, dimensions):
        self.COLOR_EMPTY = (255, 255, 255)

        self.surf = pygame.Surface(dimensions, flags=pygame.SCALED)
        self.surf.fill(self.COLOR_EMPTY)
        self.rect = self.surf.get_rect()

class StorageField(pygame.sprite.Sprite):
    def __init__(self, parent_surface, position, size, font_size=0):
        super().__init__()
        
        if font_size == 0:
            font_size = int(size[1] * 0.66)
            
        self.parent_surface = parent_surface
        
        self.value = 0
        self.COLOR_EMPTY = (255, 255, 255)
        self.FONT_COLOR = (128, 128, 128)
        
        self.position = position
        self.width =  size[0]
        self.height = size[1]        
        
        self.surf = pygame.Surface(size, flags=pygame.SCALED)
        self.surf.fill(self.COLOR_EMPTY)
        self.surf_rect = self.surf.get_rect()
        self.surf_rect.topleft = self.position
        
        self.parent_surface.blit(self.surf, self.position)
        
        self.text_surface = pygame.Surface(size, flags=pygame.SCALED)
        
        self.font = pygame.font.SysFont('Arial', font_size)
        self.text = self.font.render('12345', True, BLACK)
        self.text_rect = self.text.get_rect()
        self.text_rect.topleft = ((0, 0))
        # self.text_rect.topleft = (self.position[0] + self.width + MARGIN, self.position[1] + MARGIN)
        
        # self.text_surface.blit(self.text, self.text_rect)
        # self.parent_surface.blit(self.text_surface, self.position)
        # self.parent_surface.blit(self.text, self.position)
        self.surf.blit(self.text, self.text_rect)
        
    def update_value(self, value):
        print(f"StorageField.update_value: {value}")
        self.value = value
        self.text = self.font.render(str(self.value), True, BLACK)
        self.surf.blit(self.text, self.text_rect)
        # self.text_surface.blit(self.text, self.text_rect)
        # self.parent_surface.blit(self.surf, self.position)

class PlantationStorageField(pygame.sprite.Sprite):
    def __init__(self, parent_surf, position, plantation_dimensions, font_size):        
        super().__init__()
        self.COLOR_EMPTY = (255, 255, 255)
        self.FONT_COLOR = (128, 128, 128)

        self.parent_surf = parent_surf
        self.position = position
        
        self.width = plantation_dimensions[0] * 2
        self.height = plantation_dimensions[1]

        self.surf = pygame.Surface(plantation_dimensions, flags=pygame.SCALED)
        self.surf.fill(self.COLOR_EMPTY)
        self.plantation_rect = self.surf.get_rect()
        self.parent_surf.blit(self.surf, self.position)

        # self.text_position = (self.position[0] + self.width // 2 + MARGIN, self.position[1] + MARGIN)
        text_position = (plantation_dimensions[0] + MARGIN, MARGIN)
        self.font = pygame.font.SysFont('Arial', font_size)
        self.text = self.font.render('88', True, self.FONT_COLOR)
        self.text_rect = self.text.get_rect()
        self.text_rect.topleft = text_position
        
    def update_value(self, value):
        print(f"PlantationStorageField.update_value: {value}")
        self.text = self.font.render(str(value), True, (0, 0, 0))
                    
class BuildingField:
    def __init__(self, dimensions):
        self.COLOR_EMPTY = (255, 255, 255)
                
        self.surf = pygame.Surface(dimensions, flags=pygame.SCALED)
        self.surf.fill(self.COLOR_EMPTY)
        self.rect = self.surf.get_rect()
        
class ResourceIndicator:        
    class ResourceType(Enum):
        CORN = 0
        INDIGO = 1
        SUGAR = 2
        TOBACCO = 3
        COFFEE = 4
        
        WORKERS = 5
        MONEY = 6
        POINTS = 7
        
    def __init__(self, dimensions):
        self.surf = pygame.Surface(dimensions, flags=pygame.SCALED)
        self.surf.fill((255, 255, 255))
        self.rect = self.surf.get_rect()
        
        font_size = int(self.surf.get_height() * 0.66)
        font_color = (0, 0, 0)
        font = pygame.font.SysFont('Arial', font_size)
        text = font.render('88', True, font_color)
        text_rect = text.get_rect()
        text_rect.topright = (self.surf.get_width() - 2, self.surf.get_height() * 0.16)
        
class CityBoard:
    def __init__(self, parent_surf, dimensions, plantation_dimensions, building_dimensions, crop_dimensions, resource_dimensions):
        self.COLOR = (48, 0, 48)
        self.parent_surf = parent_surf
        #city board is displayer on the right half of the screen
        self.surf = pygame.Surface(dimensions, flags=pygame.SCALED)
        self.surf.fill(self.COLOR)
        
        self.city_name_font_size = min(30, (self.surf.get_height() - 2 * MARGIN) // 10)
        self. plantation_coord_y = self.city_name_font_size + 2 * MARGIN
        
        self.city_name_box = self.__init_city_name_box()        
        self.plantations_storage = self.__init_plantations_storage(plantation_dimensions)
        # self.storage_field = StorageField(self.surf, (MARGIN, 2 * self.plantation_coord_y), plantation_dimensions)
        
    def update(self):
        self.surf.fill(self.COLOR)
        self.parent_surf.blit(self.surf, (self.parent_surf.get_width() // 2, 0))
        # [plantation.update_value(i) for i, plantation in enumerate(self.plantations_storage.values())]
        # [self.surf.blit(plantation.text, plantation.text_rect) for plantation in self.plantations_storage.values()]
    
    def __init_city_name_box(self):
        font = pygame.font.SysFont('Arial', self.city_name_font_size)
        text = font.render('SAN JUAN', True, (255, 255, 255))
        text_rect = text.get_rect()
        text_rect.top = (MARGIN)
        text_rect.centerx = (self.surf.get_width() // 2)
        self.surf.blit(text, text_rect)
        
    def __init_plantations_storage(self, plantation_dimensions):
        result = {}
        for i, plantation_type in enumerate(board.Plantation.PlantationType):
            item_offset = (self.surf.get_width() - 2 * MARGIN) // 6
            position = (MARGIN + i * item_offset, self.plantation_coord_y)
            plantation = StorageField(self.surf, position, plantation_dimensions)
            result[plantation_type] = plantation
            self.surf.blit(plantation.surf, plantation.position)
            result[plantation_type] = plantation
            # plantation.update_value(i)
                
        return result        

class PlayerBoard:
    def __init__(self, name, dimensions, color):
        #player board is displayed on the left half of the screen
        self.surf = pygame.Surface(dimensions, flags=pygame.SCALED)
        self.surf.fill(color)
        self.height = self.surf.get_height()
        self.rect = self.surf.get_rect()
        self._draw_borders()
        
        self.player_name_height = min(30, self.height // 6)
        self.plantations_section_width = self.surf.get_width() // 4
        self.resources_section_width = self.surf.get_width() // 4
        self.buildings_section_width = self.surf.get_width() - self.plantations_section_width - self.resources_section_width
        
        player_name_box = self._init_player_name_box(name)
        plantations = self.__init_plantations()
        buildings = self.__init_buildings()
        crops = self.__init_crops()
        resources = self.__init_resources()
        
    def update(self):
        pass
    
    def _draw_borders(self):
        #draw borders around the player board
        pygame.draw.rect(self.surf, (0, 0, 0), self.rect, 1)
    
    def _init_player_name_box(self, player_name):
        font = pygame.font.SysFont('Arial', self.player_name_height - MARGIN)
        text = font.render(player_name, True, (255, 255, 255))
        text_rect = text.get_rect()
        text_rect.topleft = (MARGIN, MARGIN)
        self.surf.blit(text, text_rect)
        
    def __init_plantations(self):
        result = []
        plantaion_height = min((self.height - self.player_name_height - MARGIN) // 4, (self.plantations_section_width - MARGIN) // 5)
        
        self.plantation_dimensions = (plantaion_height, plantaion_height)
        
        rows = [self.player_name_height + MARGIN + i * (plantaion_height + 10) for i in range(3)]
        columns = [MARGIN + i * (plantaion_height + MARGIN) for i in range(4)]
        
        for row in rows:
            for column in columns:
                plantation = PlantationField(self.plantation_dimensions)
                self.surf.blit(plantation.surf, (column, row))
                
                result.append(plantation)
            
        self.plantations_section_width = columns[-1] + plantaion_height + 10

        return result
        
    def __init_buildings(self):
        result = []
        
        building_height = self.height // 4
        building_width = min(2 * building_height, self.buildings_section_width // 6)
        building_height = building_width // 2
        
        self.building_dimensions = (building_width, building_height)
        
        row_gap = max(MARGIN, ((self.height - 2 * MARGIN)- (3 * building_height)) // 4)
        column_gap = max(MARGIN, (self.buildings_section_width - 4 * building_width) // 6)
        
        rows = [MARGIN + row_gap + i * (building_height + row_gap) for i in range(3)]
        columns = [self.plantations_section_width + MARGIN + column_gap + i * (building_width + column_gap) for i in range(4)]
        
        for row in rows:
            for column in columns:            
                building = BuildingField(self.building_dimensions)
                self.surf.blit(building.surf, (column, row))
                
                result.append(building)
                
        return result
            
    def __init_crops(self):
        result = []
        crop_height = self.height // 6
        crop_width = min(2 * crop_height, self.resources_section_width // 4)
        crop_height = crop_width // 2
        
        self.crop_dimensions = (crop_width, crop_height)
        
        crop_gap_1 = (self.resources_section_width - (3 * crop_width)) // 5
        crop_gap_2 = (self.resources_section_width - (2 * crop_width)) // 3
        
        crop_section_x = self.plantations_section_width + self.buildings_section_width
        
        for i, crop in enumerate(board.Crop.CropType):
            row = i // 3
            crop_gap = crop_gap_1 if row == 0 else crop_gap_2
            crop = ResourceIndicator(self.crop_dimensions)
            x = crop_gap + crop_section_x + (i % 3) * (crop_width + crop_gap)
            y = MARGIN + (row * (MARGIN + crop_height))
            self.surf.blit(crop.surf, (x, y))
            result.append(crop)
            
        return result
        
    def __init_resources(self):
        result = {}
        resource_height = self.height // 6
        resource_width = min(2 * resource_height, self.resources_section_width // 4)
        resource_height = resource_width // 2
        
        self.resource_dimensions = (resource_width, resource_height)
        
        resource_gap = (self.resources_section_width - (3 * resource_width)) // 5
        
        resource_section_x = self.plantations_section_width + self.buildings_section_width
        resource_section_y = self.surf.get_height()  - resource_height - MARGIN
        
        for i, resource_type in enumerate(ResourceIndicator.ResourceType):
            resource = ResourceIndicator(self.resource_dimensions)
            x = resource_gap + resource_section_x + (i % 3) * (resource_width + resource_gap)
            y = resource_section_y
            self.surf.blit(resource.surf, (x, y))
            result[resource_type] = resource

        return result
    
        
class GameScreen:
    def __init__(self, player_names):        
        pygame.init()        
        self.screen = pygame.display.set_mode([0, 0], flags=pygame.FULLSCREEN)
        # self.screen = pygame.display.set_mode([1280, 720], flags=pygame.RESIZABLE)
        self.screen.fill((0, 0, 0))
        self.screen_height = self.screen.get_height()
        
        #create player board
        player_board_color = (101, 173, 81)
        player_board_dimensions = (self.screen.get_width() / 2, self.screen.get_height() / len(player_names))
        self.player_boards = {}
        for i, player_name in enumerate(player_names):
            player_board_position = (0, i * player_board_dimensions[1])
            board = PlayerBoard(player_name, player_board_dimensions, player_board_color)
            self.player_boards[player_name] = board
            self.screen.blit(board.surf, player_board_position)

        plantation_dimensions = self.player_boards[player_names[0]].plantation_dimensions
        building_dimensions = self.player_boards[player_names[0]].building_dimensions
        crop_dimensions = self.player_boards[player_names[0]].crop_dimensions
        resource_dimensions = self.player_boards[player_names[0]].resource_dimensions
        
        #create city board on the right of the screen
        city_board_dimensions = (self.screen.get_width() / 2, self.screen.get_height())
        city_board_position = (self.screen.get_width() / 2, 0)
        self.city_board = CityBoard(self.screen, city_board_dimensions, plantation_dimensions, building_dimensions, crop_dimensions, resource_dimensions)
        
        self.screen.blit(self.city_board.surf, city_board_position)

        pygame.display.flip()

    def __del__(self):
        pygame.quit()

    def start(self):
        # player_board = PlayerBoard(self.screen)
        # player_board.update("Hello")
        # pygame.display.flip()
        
        self.running = True
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    self.running = False
           
            self.city_board.plantations_storage[board.Plantation.PlantationType.QUARRY].update_value(8)
            # self.city_board.update()
            # [board.update() for board in self.player_boards.values()]
            
            # self.screen.blit(self.city_board.surf, (self.screen.get_width() / 2, 0))
            # [self.screen.blit(board.surf, board.rect) for board in self.player_boards.values()]
            
            # pygame.display.flip()            
            # pygame.time.Clock().tick(60)
            
if __name__ == "__main__":
    player_names = ["Player 1",
                    "Player 2",
                    "Player 3",
                    "Player 4",
                    "Player 5"
                    ]
    game = GameScreen(player_names)
    game.start()
    del game