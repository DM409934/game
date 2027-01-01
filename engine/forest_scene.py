import pygame
from engine.forest_map import ForestMap
from engine.wolf import Wolf

class ForestScene:
    def __init__(self, hub):
        self.hub = hub
        self.map = ForestMap()
        self.selected_unit = None
        self.jobs = {}
        self.positions = {}
        self.cargo = {}
        self.font = pygame.font.Font(None, 32)
        self.wolves = []
        self.depot = pygame.Vector2(80, 100)
        self.spawn_wolves()
    def spawn_wolves(self):
        points = [
            (400, 200),
            (850, 400),
            (1050, 250)
        ]
        for x, y in points:
            found = False
            for offset in range(0, 401, 25):
                if found:
                    break
                for dx, dy in (
                    (offset, 0),
                    (-offset, 0),
                    (0, offset),
                    (0, -offset),
                    (offset, offset),
                    (-offset, -offset)
                ):
                    rect = pygame.Rect(0, 0, 48, 48)
                    rect.center = (x + dx, y + dy)
                    if not self.map.bounds.contains(rect):
                        continue
                    if any(
                        rect.colliderect(node["rect"])
                        for node in self.map.resource_nodes
                    ):
                        continue
                    if any(
                        rect.colliderect(wolf.rect)
                        for wolf in self.wolves
                    ):
                        continue
                    self.wolves.append(
                        Wolf(
                            rect.centerx,
                            rect.centery,
                            self.map.bounds
                        )
                    )
                    found = True
                    break
    def enter(self):
        self.selected_unit = None
        self.jobs.clear()
        self.positions.clear()
        self.cargo.clear()
        for i, unit in enumerate(self.hub.units):
            self.positions[unit] = unit.position.copy()
            unit.selected = False
            unit.position = pygame.Vector2(
                80 + (i % 6) * 50,
                100 + (i // 6) * 50
            )
            unit.target = unit.position.copy()
            unit.rect.center = unit.position
    def leave(self):
        self.jobs.clear()
        self.cargo.clear()
        self.selected_unit = None
        for unit, position in self.positions.items():
            unit.position = position.copy()
            unit.target = position.copy()
            unit.rect.center = position
            unit.selected = False
        self.hub.selected_unit = None
        self.positions.clear()
    def handle_click(self, pos, button=1):
        if button != 1:
            return
        for unit in reversed(self.hub.units):
            if unit.rect.collidepoint(pos):
                for other in self.hub.units:
                    other.selected = False
                unit.selected = True
                self.selected_unit = unit
                return
        unit = self.selected_unit
        if unit is None:
            return
        if unit in self.cargo:
            return
        self.jobs.pop(unit, None)
        for node in self.map.resource_nodes:
            if node["rect"].collidepoint(pos):
                unit.move(node["rect"].center)
                self.jobs[unit] = [node, 0.0]
                return
        if self.map.bounds.collidepoint(pos):
            unit.move(pos)
    def update(self, dt):
        for wolf in self.wolves:
            wolf.update(dt, self.map.resource_nodes)
        for unit in self.hub.units:
            unit.update(dt)
        for unit, resource in list(self.cargo.items()):
            if unit.position.distance_to(self.depot) > 5:
                continue
            if resource == "wood":
                self.hub.resources.add_wood(1)
            else:
                self.hub.resources.add_stone(1)
            del self.cargo[unit]
        for unit, job in list(self.jobs.items()):
            node = job[0]
            if not any(
                node is other
                for other in self.map.resource_nodes
            ):
                del self.jobs[unit]
                continue
            if unit.position.distance_to(
                node["rect"].center
            ) > 3:
                continue
            if any(
                wolf.near(unit)
                for wolf in self.wolves
            ):
                continue
            job[1] += dt
            if job[1] < 1.5:
                continue
            self.cargo[unit] = node["kind"]
            self.map.resource_nodes.remove(node)
            self.map.decorations = [
                (image, rect)
                for image, rect in self.map.decorations
                if rect is not node["rect"]
            ]
            unit.move(self.depot)
            del self.jobs[unit]
    def draw(self, screen):
        self.map.draw(screen)
        pygame.draw.circle(
            screen,
            (220, 180, 60),
            self.depot,
            22,
            3
        )
        for wolf in self.wolves:
            wolf.draw(screen)
        for unit in self.hub.units:
            unit.draw(screen)
            if unit in self.cargo:
                resource = self.cargo[unit]
                if resource == "wood":
                    color = (139, 90, 43)
                else:
                    color = (160, 160, 160)
                pygame.draw.rect(
                    screen,
                    color,
                    (
                        unit.rect.centerx - 6,
                        unit.rect.top - 10,
                        12,
                        8
                    )
                )
        lines = [
            "Forest | ESC - Fortress",
            f"Wood: {self.hub.resources.wood}",
            f"Stone: {self.hub.resources.stone}"
        ]
        for i, line in enumerate(lines):
            label = self.font.render(
                line, True, (255, 255, 255)
            )
            screen.blit(label, (20, 15 + i * 30))
