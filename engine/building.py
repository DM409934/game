import pygame
from engine.assets import load_sprite

class Building:
    def __init__(self, kind, x, y):
        self.kind = kind
        if kind == "fortress":
            size = 210
        else:
            size = 128
        self.image = load_sprite(
    f"Sprites/Buildings/{kind}Blue.png"
        )
        width, height = self.image.get_size()
        scale = size / max(width, height)
        self.image = pygame.transform.scale(
        self.image,
        (int(width * scale), int(height * scale))
        )
        self.rect = self.image.get_rect(
            center=(x, y)
        )
    def draw(self, screen):
        screen.blit(self.image, self.rect)
