import random
import pygame
from engine.map import GameMap
from engine.assets import load_sprite

class ForestMap(GameMap):
    def __init__(self, seed=409):
        super().__init__()
        self.bounds = pygame.Rect(
            0, 0,
            self.width * self.tile_size,
            self.height * self.tile_size
        )
        self.tree_image = load_sprite(
            "Sprites/Resources/Tree.png", (96, 96)
        )
        self.rock_image = load_sprite(
            "Sprites/Resources/Rock.png", (32, 32)
        )
        self.decorations = []
        self.resource_nodes = []
        self.generate(seed)
    def generate(self, seed):
        rng = random.Random(seed)
        self.decorations.clear()
        self.resource_nodes.clear()
        occupied = []
        for kind, image, count in (
            ("wood", self.tree_image, 28),
            ("stone", self.rock_image, 16)
        ):
            placed = 0
            for attempt in range(500):
                if placed >= count:
                    break
                x = rng.randint(64, self.bounds.width - 64)
                y = rng.randint(64, self.bounds.height - 64)
                rect = image.get_rect(center=(x, y))
                if not self.bounds.contains(rect):
                    continue
                if any(rect.colliderect(other.inflate(16, 16))
                       for other in occupied):
                    continue
                occupied.append(rect)
                self.resource_nodes.append({
                    "kind": kind,
                    "rect": rect
                })
                self.decorations.append((image, rect))
                placed += 1
        self.decorations.sort(
            key=lambda item: item[1].bottom
        )
    def draw(self, screen):
        super().draw(screen)
        for image, rect in self.decorations:
            screen.blit(image, rect)