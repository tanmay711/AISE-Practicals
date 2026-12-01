# Practical 1: Intelligent Agent - Simple Reflex Vacuum Cleaner Agent

# Initialize environment state for Room A and Room B
rooms = {
    "A": input("Enter status of Room A (Clean/Dirty): ").strip().capitalize(),
    "B": input("Enter status of Room B (Clean/Dirty): ").strip().capitalize(),
}
location = input("Enter starting location (A/B): ").strip().upper()


def reflex_agent(loc, status):
    # Condition-action rules based on current percept (location, status)
    if status == "Dirty":
        return "Suck"
    elif loc == "A":
        return "Move Right"
    else:
        return "Move Left"


print("\n--- Vacuum Cleaner Agent Started ---")

while rooms["A"] == "Dirty" or rooms["B"] == "Dirty":
    status = rooms[location]
    print(f"\nPercept: (Room {location}, {status})")

    action = reflex_agent(location, status)
    print(f"Action : {action}")

    if action == "Suck":
        rooms[location] = "Clean"
    elif action == "Move Right":
        location = "B"
    else:
        location = "A"

print("\n--- Final Environment ---")
print("Room A:", rooms["A"])
print("Room B:", rooms["B"])
print("Agent Location: Room", location)


# -----------------------------------------
# ALGORITHM:
# 1. Start the program and initialize the agent environment.
# 2. Define the environment with two rooms, A and B, and input their status (Clean or Dirty).
# 3. Input the starting location of the vacuum cleaner (A or B).
# 4. Repeat while any room is Dirty:
#    a. Perceive the current location and its status.
#    b. If the current room is Dirty, choose the SUCK action and mark the room Clean.
#    c. If the current room is Clean, choose MOVE RIGHT (from A to B) or MOVE LEFT (from B to A).
# 5. Display the final environment state once both rooms are Clean.
# 6. Stop.
# -----------------------------------------
