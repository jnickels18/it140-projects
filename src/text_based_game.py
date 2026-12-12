"""The Forgotten Dungeon: A text-based adventure to collect six relics."""
# Jeff Nichols


def show_instructions():
    """Display the game objective and available commands."""
    print("The Forgotten Dungeon: Trial of the Six Relics")
    print("Collect all six relics before entering the Warden's Lair.")
    print("Move commands: go north, go south, go east, go west")
    print("Collect items: get item name")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print("-------------------------")
    print("You are in the", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see:", rooms[current_room]["item"])

    print("-------------------------")


def main():
    """Run the main gameplay loop."""
    # Dictionary linking rooms, directions, and collectible relics.
    rooms = {
        "Entrance Hall": {
            "west": "Ritual Chamber",
            "north": "Warden's Lair"
        },
        "Ritual Chamber": {
            "east": "Entrance Hall",
            "north": "Abandoned Armory",
            "item": "Crystal Key"
        },
        "Abandoned Armory": {
            "south": "Ritual Chamber",
            "north": "Forgotten Library",
            "item": "Enchanted Sword"
        },
        "Forgotten Library": {
            "south": "Abandoned Armory",
            "east": "Alchemy Laboratory",
            "item": "Ancient Spellbook"
        },
        "Alchemy Laboratory": {
            "west": "Forgotten Library",
            "east": "Treasury",
            "item": "Healing Elixir"
        },
        "Treasury": {
            "west": "Alchemy Laboratory",
            "south": "Flooded Crypt",
            "item": "Cursed Crown"
        },
        "Flooded Crypt": {
            "north": "Treasury",
            "west": "Warden's Lair",
            "item": "Moonstone Amulet"
        },
        "Warden's Lair": {
            "south": "Entrance Hall",
            "east": "Flooded Crypt"
        }
    }

    current_room = "Entrance Hall"
    inventory = []

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)
        command = input("Enter your move: ").strip()
        command_parts = command.lower().split()

        if len(command_parts) == 2 and command_parts[0] == "go":
            direction = command_parts[1]
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                print("You move to the", current_room)
            else:
                print("You cannot go that way!")
        elif command.lower().startswith("get "):
            item_name = command[4:].strip()
                
            if (
                "item" in rooms[current_room]
                and item_name.lower() == rooms[current_room]["item"].lower()
            ):
                inventory.append(rooms[current_room]["item"])
                print("You collected the", rooms[current_room]["item"])
                del rooms[current_room]["item"]
            else:
                print("That item is not available in this room.")

        else:
            print("Invalid command. Use 'go direction' or 'get item name'.")

        # Entering the Warden's Lair ends the game with a win or a loss.
        if current_room == "Warden's Lair":
            if len(inventory) == 6:
                print("Congratulations! You defeated the Dungeon Warden!")
                print("You collected all six relics and won the game!")
            else:
                print("The Dungeon Warden has defeated you!")
                print("Game over! You needed all six relics.")
            break    

if __name__ == "__main__":
    main()
