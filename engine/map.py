import pygame
from engine.assets import load_sprite

class GameMap:
    def __init__(self):
        self.tile_size = 32
        self.width = 40
        self.height = 23

        self.grass = load_sprite(
            "Sprites/Background/Grass.png",
            (32, 32)
        )
    def draw(self, screen):
        for y in range(self.height):
            for x in range(self.width):
                screen.blit(
                    self.grass,
                    (x * self.tile_size, y * self.tile_size)
                )
