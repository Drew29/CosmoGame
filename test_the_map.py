import time

from story_data.Room import Room
from management.game_manager import GameManager
from management.music_manager import MusicManager
from objects.enemies.utah_fan import UtahFan

def handle_room_input(room):
    decision = input("Where do you want to go?\n")

    if decision in room.exits:
        return room.exits[decision]

    return room


start = Room("Start", "You are at the beginning of a great adventure")
next = Room("Hallway", "A hallway where you can't even see the end")
end = Room("End", "Your amazing adventure is over!")
side_room = Room("Secret Treasure Room", "You find an amazing secret treasure room!")
start.connect("front", "back", next)
next.connect("front", "back", end)
next.connect("side", "back", side_room)

next.add_enemies(["Utah Fan"])

music = MusicManager("music/Battle.wav")
game_manager = GameManager("Bob")

current_room = start
while True:
    print("You are at the " + current_room.name + ", " + current_room.description)
    time.sleep(.5)
    if current_room.enemies:
        exp = game_manager.battle_begin(current_room.enemies, music)
        game_manager.battle_end(music, exp)
    if current_room == end:
        print("You win!")
        break

    current_room = handle_room_input(current_room)

