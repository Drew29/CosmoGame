import time

from story_data.Room import Room
from management.game_manager import GameManager
from management.music_manager import MusicManager
from objects.enemies.utah_fan import UtahFan

music = MusicManager("music/Battle.wav")
game_manager = GameManager("Bob")

def handle_room_input(room):
    decision = input(game_manager.player.name + " ~ ")

    if decision == "quit":
        raise SystemExit

    if decision == "list":
        if len(room.exits) == 1:
            print("You see a door " + list(room.exits.keys())[0])
        else:
            print("You see doors ")
            for i in range(len(room.exits)-1):
                print(list(room.exits.keys())[i], end=", ")
            print("and " + list(room.exits.keys())[-1])
        return room


    if decision in room.exits:
        door = room.exits[decision]

        if door.locked:
            print("That door is locked you stupid person")
            return room

        if room is door.room_1:
            return door.room_2
        else:
            return door.room_1

    if decision in room.commands:
        command = room.commands[decision]
        command(room)
        return room

    print("Invalid command")
    return room


start = Room("Start", "The beginning of a great adventure")
n = Room("Hallway", "A hallway where you can't even see the end")
end = Room("End", "Your amazing adventure is over!")
side_room = Room("Secret Treasure Room", "You find an amazing secret treasure room!")
start.connect("north", "south", n)
n.connect("north", "south", end, True)
n.connect("east", "west", side_room)

def investigate_side(room):
    if not room.searched:
        print("You found a key!")
        room.searched = True
        game_manager.player.items.append("end_key")
    else:
        print("There's nothing here")

side_room.searched = False
side_room.add_command("investigate", investigate_side)

def open_end_door(room):
    if "end_key" in game_manager.player.items:
        room.exits["north"].unlock_door()
        print("You unlocked the door!")
n.add_command("unlock door", open_end_door)

n.add_enemies(["Utah Fan"])
n.add_enemies(["Utah Fan"])


current_room = start

print("You are at the " + current_room.name + ", " + current_room.description)
while True:
    time.sleep(.5)
    if current_room.enemies:
        exp = game_manager.battle_begin(current_room.enemies, music)
        game_manager.battle_end(music, exp, current_room)


    if game_manager.player.is_dead:
        print("Game Over")
        break

    if current_room == end:
        print("However")
        time.sleep(1)
        print("You have a final test.")
        time.sleep(2)
        exp = game_manager.battle_begin(["Dr. Crandall"], music)
        game_manager.battle_end(music, exp, current_room)
        print("You win! You beat the game!")
        break

    next_room = handle_room_input(current_room)
    if next_room != current_room:
        current_room = next_room
        print("You are at the " + current_room.name + ", " + current_room.description)

