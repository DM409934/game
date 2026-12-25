import pygame
from engine.map import GameMap

class Hub:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("arial", 32)
        self.title_font = pygame.font.SysFont("arial", 48)
        self.workers = 0
        self.hire_button = pygame.Rect(490, 400, 300, 60)
        self.game_map = GameMap()

    def draw(self):
        self.game_map.draw(self.screen)
        title = self.title_font.render(
            "Your Fortress", True, (255, 255, 255)
        )
        self.screen.blit(title, (450, 120))
        workers_text = self.font.render(
            f"Workers: {self.workers}",
            True, (255, 255, 255)
        )
        self.screen.blit(workers_text, (520, 280))
        pygame.draw.rect(
            self.screen, (65, 100, 65), self.hire_button
        )
        button_text = self.font.render(
            "Hire Worker", True, (255, 255, 255)
        )
        text_rect = button_text.get_rect(
            center=self.hire_button.center
        )
        self.screen.blit(button_text, text_rect)
    def handle_click(self, pos):
        if self.hire_button.collidepoint(pos):
            self.workers += 1