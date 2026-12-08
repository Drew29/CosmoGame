class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {}
        self.enemies = []

    def connect(self, direction_to, direction_back, room):
        self.exits[direction_to] = room
        room.exits[direction_back] = self

    def add_enemies(self, enemy_list):
        for enemy in enemy_list:
            self.enemies.append(enemy)

    def remove_enemies(self):
        self.enemies.clear()