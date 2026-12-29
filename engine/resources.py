class Resources:
    def __init__(self):
        self.wood = 0
        self.stone = 0
    def add_wood(self, amount):
        self.wood += amount
    def add_stone(self, amount):
        self.stone += amount
    def save(self):
        return {
            "wood": self.wood,
            "stone": self.stone
        }
    def load(self, data):
        self.wood = data.get("wood", 0)
        self.stone = data.get("stone", 0)