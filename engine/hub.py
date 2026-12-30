import pygame
from engine.map import GameMap
from engine.building import Building
from engine.unit import Unit
from engine.resources import Resources

class Hub:
    def __init__(self, screen):
        self.screen = screen
        self.game_map = GameMap()
        self.font = pygame.font.Font(None, 32)
        self.title_font = pygame.font.Font(None, 48)
        self.workers = 0
        self.units = []
        self.selected_unit = None
        self.resources = Resources()
        self.buildings = [
            Building("Castle", 640, 320)
        ]
        self.selected_building = None
        self.moving_building = None
        self.move_mode = False
        self.hire_button = pygame.Rect(20, 640, 200, 50)
        self.barracks_button = pygame.Rect(240, 640, 200, 50)
        self.move_button = pygame.Rect(460, 640, 220, 50)
        self.forest_button = pygame.Rect(900, 640, 250, 50)
    def handle_click(self, pos, button=1):
        if button == 3:
            self.selected_building = None
            self.moving_building = None
            self.move_mode = False
            return
        if button != 1:
            return
        if self.hire_button.collidepoint(pos):
            fortress = self.buildings[0]
            unit = Unit(
                fortress.rect.right + 30,
                fortress.rect.centery
            )
            self.units.append(unit)
            self.workers += 1
            return
        if self.barracks_button.collidepoint(pos):
            self.selected_building = "barracks"
            self.moving_building = None
            self.move_mode = False
            return
        if self.move_button.collidepoint(pos):
            self.selected_building = None
            self.moving_building = None
            self.move_mode = True
            return
        if self.move_mode:
            if self.moving_building is None:
                for building in reversed(self.buildings):
                    if building.rect.collidepoint(pos):
                        self.moving_building = building
                        break
            else:
                rect = self.moving_building.rect.copy()
                rect.center = pos
                if self.can_place(rect, self.moving_building):
                    self.moving_building.rect.center = pos
                    self.moving_building = None
                    self.move_mode = False
            return
        if self.selected_building:
            building = Building(self.selected_building, *pos)
            if self.can_place(building.rect):
                self.buildings.append(building)
                self.selected_building = None
            return
        for unit in reversed(self.units):
            if unit.rect.collidepoint(pos):
                for other in self.units:
                    other.selected = False
                unit.selected = True
                self.selected_unit = unit
                return
        if self.selected_unit is not None:
            self.selected_unit.move(pos)
    def can_place(self, rect, ignored=None):
        if not self.screen.get_rect().contains(rect):
            return False
        for button in (
            self.hire_button,
            self.barracks_button,
            self.move_button
        ):
            if rect.colliderect(button):
                return False
        for building in self.buildings:
            if building is ignored:
                continue
            if rect.colliderect(building.rect):
                return False
        return True
    def draw(self):
        self.game_map.draw(self.screen)
        for building in self.buildings:
            if building is not self.moving_building:
                building.draw(self.screen)
        if self.selected_building:
            preview = Building(
                self.selected_building,
                *pygame.mouse.get_pos()
            )
            preview.image.set_alpha(150)
            preview.draw(self.screen)
        for unit in self.units:
            unit.draw(self.screen)
        if self.moving_building:
            image = self.moving_building.image.copy()
            image.set_alpha(150)
            rect = image.get_rect(
                center=pygame.mouse.get_pos()
            )
            self.screen.blit(image, rect)
        title = self.title_font.render(
            "Your Fortress", True, (255, 255, 255)
        )
        self.screen.blit(title, (20, 20))
        workers = self.font.render(
            f"Workers: {self.workers}",
            True, (255, 255, 255)
        )
        wood = self.font.render(
            f"Wood: {self.resources.wood}",
            True, (255, 255, 255)
        )
        self.screen.blit(wood, (1000, 20))
        stone = self.font.render(
            f"Stone: {self.resources.stone}",
            True, (255, 255, 255)
        )
        self.screen.blit(stone, (1000, 60))
        self.screen.blit(workers, (20, 70))
        buttons = [
            (self.hire_button, "Hire Worker"),
            (self.barracks_button, "Build Barracks"),
            (self.move_button, "Move Building"),
            (self.forest_button, "Go to Forest")
        ]
        for rect, text in buttons:
            pygame.draw.rect(
                self.screen, (50, 80, 140), rect
            )
            label = self.font.render(
                text, True, (255, 255, 255)
            )
            self.screen.blit(
                label, label.get_rect(center=rect.center)
            )
    def update(self, dt):
        for unit in self.units:
            unit.update(dt)
