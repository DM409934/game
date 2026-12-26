import pygame
from engine.map import GameMap
from engine.building import Building

class Hub:
    def __init__(self, screen):
        self.screen = screen
        self.game_map = GameMap()
        self.font = pygame.font.Font(None, 32)
        self.title_font = pygame.font.Font(None, 48)
        self.workers = 0
        self.buildings = [
            Building("fortress", 640, 320)
        ]
        self.selected_building = None
        self.hire_button = pygame.Rect(
            20, 640, 200, 50
        )
        self.barracks_button = pygame.Rect(
            240, 640, 200, 50
        )
    def handle_click(self, pos, button=1):
        if button == 3:
            self.selected_building = None
            return
        if button != 1:
            return
        if self.hire_button.collidepoint(pos):
            self.workers += 1
            return
        if self.barracks_button.collidepoint(pos):
            self.selected_building = "barracks"
            return
        if self.selected_building:
            building = Building(
                self.selected_building,
                pos[0],
                pos[1]
            )
            if self.can_place(building):
                self.buildings.append(building)
                self.selected_building = None
    def can_place(self, building):
        if not self.screen.get_rect().contains(
            building.rect
        ):
            return False
        if building.rect.bottom > 620:
            return False
        for other in self.buildings:
            if building.rect.colliderect(other.rect):
                return False
        return True
    def draw(self):
        self.game_map.draw(self.screen)
        for building in self.buildings:
            building.draw(self.screen)
        title = self.title_font.render(
            "Your Fortress", True, (255, 255, 255)
        )
        self.screen.blit(title, (20, 20))
        workers = self.font.render(
            f"Workers: {self.workers}",
            True, (255, 255, 255)
        )
        self.screen.blit(workers, (20, 70))
        pygame.draw.rect(
            self.screen, (50, 80, 140),
            self.hire_button
        )
        pygame.draw.rect(
            self.screen, (50, 80, 140),
            self.barracks_button
        )
        hire = self.font.render(
            "Hire Worker", True, (255, 255, 255)
        )
        barracks = self.font.render(
            "Build Barracks", True, (255, 255, 255)
        )
        self.screen.blit(
            hire, hire.get_rect(center=self.hire_button.center)
        )
        self.screen.blit(
            barracks,
            barracks.get_rect(center=self.barracks_button.center)
        )
        if self.selected_building:
            preview = Building(
                self.selected_building,
                *pygame.mouse.get_pos()
            )
            preview.image.set_alpha(150)
            preview.draw(self.screen)
