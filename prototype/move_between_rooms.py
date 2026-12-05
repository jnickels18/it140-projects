"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


current_room = "Great Hall"

print("Welcome to the Dragon Text Adventure Game!")
print("Enter 'go' followed by a direction (north, south, east, west), or 'exit' to quit.")

while current_room != "exit":
    print("You are in the", current_room)
    command = input("Enter your move: ").strip()

    if command.lower() == "exit":
        current_room = "exit"

    elif len(command.split()) == 2 and command.lower().split()[0] == "go":
        direction = command.lower().split()[1]

        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
            print("You moved to the", current_room)
        else:
            print("You cannot go that way!")

    else:
        print("Invalid command. Please enter 'go' followed by a direction, or 'exit'.")
