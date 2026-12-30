import pygame
from engine.forest_map import ForestMap

class ForestScene:
    def __init__(self, hub):
        self.hub = hub
        self.map = ForestMap()
        self.selected_unit = None
        self.jobs = {}
        self.positions = {}
        self.font = pygame.font.Font(None, 32)
    def enter(self):
        self.selected_unit = None
        self.jobs.clear()
        self.positions.clear()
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
        self.jobs.pop(unit, None)
        for node in self.map.resource_nodes:
            if node["rect"].collidepoint(pos):
                unit.move(node["rect"].center)
                self.jobs[unit] = [node, 0.0]
                return
        if self.map.bounds.collidepoint(pos):
            unit.move(pos)
    def update(self, dt):
        for unit in self.hub.units:
            unit.update(dt)
        for unit, job in list(self.jobs.items()):
            node, elapsed = job
            if not any(
                node is other for other in self.map.resource_nodes
            ):
                del self.jobs[unit]
                continue
            if unit.position.distance_to(node["rect"].center) > 3:
                continue
            job[1] += dt
            if job[1] < 1.5:
                continue
            if node["kind"] == "wood":
                self.hub.resources.add_wood(1)
            else:
                self.hub.resources.add_stone(1)
            self.map.resource_nodes.remove(node)
            self.map.decorations = [
                (image, rect)
                for image, rect in self.map.decorations
                if rect is not node["rect"]
            ]
            del self.jobs[unit]
    def draw(self, screen):
        self.map.draw(screen)
        for unit in self.hub.units:
            unit.draw(screen)
        lines = [
            "Forest | ESC - Fortress",
            f"Wood: {self.hub.resources.wood}",
            f"Stone: {self.hub.resources.stone}"
        ]
        for i, line in enumerate(lines):
            label = self.font.render(line, True, (255, 255, 255))
            screen.blit(label, (20, 15 + i * 30))
