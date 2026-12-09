class Door:
    def __init__(self, room_1, room_2, locked=False):
        self.room_1 = room_1
        self.room_2 = room_2
        self.locked = locked

    def unlock_door(self):
        self.locked = False