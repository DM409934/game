import pygame
from engine.menu import Menu
from engine.hub import Hub
from engine.forest_map import ForestMap

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Forest Rivals")
        self.clock = pygame.time.Clock()
        self.running = True
        self.menu = Menu(self.screen)
        self.hub = Hub(self.screen)
        self.forest = ForestMap()
        self.current_scene = "menu"
    def run(self):
        try:
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            if self.current_scene == "forest":
                                self.current_scene = "hub"
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if self.current_scene == "menu":
                            if event.button == 1:
                                action = self.menu.handle_click(event.pos)
                                if action == "Play":
                                    self.current_scene = "hub"
                                elif action == "Exit":
                                    self.running = False
                        elif self.current_scene == "hub":
                            if (
                                event.button == 1
                                and self.hub.forest_button.collidepoint(event.pos)
                            ):
                                self.current_scene = "forest"
                            else:
                                self.hub.handle_click(
                                    event.pos, event.button
                                )
                if self.current_scene == "menu":
                    self.menu.draw()
                elif self.current_scene == "hub":
                    self.hub.draw()
                elif self.current_scene == "forest":
                    self.forest.draw(self.screen)
                pygame.display.flip()
                dt = self.clock.tick(60) / 1000
                if self.current_scene == "hub":
                    self.hub.update(dt)
        finally:
            pygame.quit()
