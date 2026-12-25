import pygame
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"

def load_sprite(path, size=None):
    sprite_path = ASSETS_DIR / path
    try:
        image = pygame.image.load(sprite_path).convert_alpha()
        if size:
            image = pygame.transform.scale(image, size)
        return image
    except (pygame.error, FileNotFoundError):
        print(f"Sprite not found: {sprite_path}")
        return pygame.Surface(size or (64, 64), pygame.SRCALPHA)
