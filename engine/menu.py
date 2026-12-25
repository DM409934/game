import pygame

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("arial", 36)
        self.title_font = pygame.font.SysFont ("arial", 72)
        
        self.button = {
            "Play": pygame.Rect (490, 280, 300, 60),
            "Settings": pygame.Rect(490, 360, 300, 60),
            "Exit": pygame.Rect(490, 440, 300, 60)
        }
      
    def draw(self):
        self.screen.fill((35, 48, 38))

        title = self.title_font.render(
            "Forest Rivals", True, (255, 255, 255)
        )

        title_rect = title.get_rect(center=(640, 150))
        self.screen.blit(title, title_rect)

        for name, rect in self.button.items():
            pygame.draw.rect(
                self.screen, (65, 90, 65), rect
            )

            text = self.font.render(
                name, True, (255, 255, 255)
            )

            text_rect = text.get_rect(center=rect.center)
            self.screen.blit(text, text_rect)
    def handle_click(self, pos):
        for name,rect in self.button.items():
            if rect.collidepoint(pos):
                return name
            
        return None
