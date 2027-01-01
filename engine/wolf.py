import pygame
from engine.assets import load_sprite

class Wolf:
    def __init__(self, x, y, bounds):
        self.bounds = bounds
        self.position = pygame.Vector2(x, y)
        self.speed = 45
        self.radius = 65
        self.image = None
        try:
            self.image = load_sprite(
                "Sprites/Animals/Wolf.png", (51, 32)
            )
        except (FileNotFoundError, pygame.error):
            pass
        self.rect = pygame.Rect(0, 0, 48, 48)
        self.rect.center = (x, y)
        self.target = self.position.copy()
        self.choose_target()
    def choose_target(self):
        import random
        self.target = pygame.Vector2(
            random.randint(self.bounds.left + 24,
                           self.bounds.right - 24),
            random.randint(self.bounds.top + 24,
                           self.bounds.bottom - 24)
        )
    def update(self, dt, obstacles):
        direction = self.target - self.position
        distance = direction.length()
        if distance < 2:
            self.choose_target()
            return
        step = min(self.speed * dt, distance)
        new_position = self.position + direction.normalize() * step
        rect = self.rect.copy()
        rect.center = (round(new_position.x), round(new_position.y))
        if any(rect.colliderect(node["rect"]) for node in obstacles):
            self.choose_target()
            return
        self.position = new_position
        self.rect.center = (
            round(self.position.x), round(self.position.y)
        )
    def near(self, unit):
        return self.position.distance_to(unit.position) < self.radius
    def draw(self, screen):
        if self.image is not None:
            screen.blit(self.image, self.rect)
        else:
            pygame.draw.ellipse(screen, (90, 90, 100), self.rect)