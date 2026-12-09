from story_data.Door import Door

class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {}
        self.enemies = []
        self.commands = {}

    def connect(self, direction_to, direction_back, room, locked=False):
        door = Door(self, room, locked)
        self.exits[direction_to] = door
        room.exits[direction_back] = door

    def add_enemies(self, enemy_list):
        for enemy in enemy_list:
            self.enemies.append(enemy)

    def add_command(self, name, function):
        self.commands[name] = function

    def remove_enemies(self):
        self.enemies.clear()