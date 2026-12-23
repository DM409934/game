import pygame

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Forest Rivals")
        self.clock = pygame.time.Clock()
        self.running = True
    def run(self):
        try:
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                        
                self.screen.fill ((35,48,38))          
                pygame.display.flip()          
                self.clock.tick(60)
        finally:
            pygame.quit()