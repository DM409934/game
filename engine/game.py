import pygame
from engine.menu import Menu

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Forest Rivals")
        self.clock = pygame.time.Clock()
        self.running = True
        self.menu = Menu(self.screen)
    def run(self):
        try:
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:
                            action = self.menu.handle_click(event.pos)

                            if action == "Exit":
                                self.running = False
                self.menu.draw()
                pygame.display.flip()
                self.clock.tick(60)
        finally:
            pygame.quit()
