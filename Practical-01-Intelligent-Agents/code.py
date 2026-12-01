"""
Practical 1: Intelligent Agents (Simple Reflex Vacuum Cleaner Agent)
Demonstrates how a simple reflex agent senses its environment (percepts)
and decides which action to take using condition-action rules.
"""


def get_room_status(room_name):
    """Prompt the user for a valid room status ('Clean' or 'Dirty')."""
    while True:
        status = input(f"Enter initial status of Room {room_name} (Clean/Dirty): ").strip().capitalize()
        if status in ("Clean", "Dirty"):
            return status
        print("Invalid input. Please enter 'Clean' or 'Dirty'.")


def get_starting_location():
    """Prompt the user for a valid starting location ('A' or 'B')."""
    while True:
        location = input("Enter starting location of the Vacuum Agent (A/B): ").strip().upper()
        if location in ("A", "B"):
            return location
        print("Invalid input. Please enter 'A' or 'B'.")


def simple_reflex_agent(location, status):
    """
    Simple Reflex Agent decision function.
    Selects an action based ONLY on the current percept (location, status).
    """
    # Condition-Action Rules:
    # 1. If the current room is Dirty, clean it using 'Suck'.
    if status == "Dirty":
        return "Suck"
    # 2. If Room A is Clean, move right to Room B.
    elif location == "A":
        return "Move Right"
    # 3. If Room B is Clean, move left to Room A.
    else:
        return "Move Left"


def run_vacuum_simulation():
    """Simulate the Vacuum Cleaner Agent sensing and acting in a two-room environment."""
    print("=== Simple Reflex Agent: Vacuum Cleaner Simulation ===")

    # Initialize the environment state from user input
    environment = {
        "A": get_room_status("A"),
        "B": get_room_status("B"),
    }
    agent_location = get_starting_location()

    print("\nInitial Environment:", environment)
    print(f"Agent Starting Location: Room {agent_location}")
    print("\n--- Agent Execution Trace ---")

    step = 1
    max_steps = 10  # Safety limit to prevent infinite loops

    while step <= max_steps:
        # Stop when the goal (both rooms clean) is achieved
        if environment["A"] == "Clean" and environment["B"] == "Clean":
            print(f"\nStep {step}: Percept = (Room {agent_location}, {environment[agent_location]})")
            print("Decision / Action: NoOp (All rooms are already Clean!)")
            break

        # Step 1: Sense the current environment (percept = current location and its status)
        current_status = environment[agent_location]
        print(f"\nStep {step}:")
        print(f"  Percept Sensed -> Location: Room {agent_location}, Status: {current_status}")

        # Step 2: Decide the action using simple reflex condition-action rules
        action = simple_reflex_agent(agent_location, current_status)
        print(f"  Action Decided -> {action}")

        # Step 3: Execute the action and update the environment
        if action == "Suck":
            environment[agent_location] = "Clean"
            print(f"  Effect         -> Room {agent_location} has been cleaned.")
        elif action == "Move Right":
            agent_location = "B"
            print("  Effect         -> Agent moved to Room B.")
        elif action == "Move Left":
            agent_location = "A"
            print("  Effect         -> Agent moved to Room A.")

        print(f"  Environment    -> {environment}")
        step += 1

    print("\n--- Final Environment State ---")
    print(f"Room A: {environment['A']}")
    print(f"Room B: {environment['B']}")
    print(f"Final Agent Location: Room {agent_location}")


if __name__ == "__main__":
    run_vacuum_simulation()


# -----------------------------------------
# ALGORITHM:
# 1. Start the program.
# 2. Initialize the environment by taking the status (Clean or Dirty) of Room A and Room B from the user.
# 3. Take the starting location of the vacuum agent (Room A or Room B) from the user.
# 4. Repeat until both rooms are Clean:
#    a. Sense the current percept: (current location, status of current room).
#    b. Apply the simple reflex condition-action rules:
#       - If the current room is Dirty, choose the action "Suck" and mark the room Clean.
#       - Else if the agent is in Room A, choose "Move Right" to go to Room B.
#       - Else (agent is in Room B and it is Clean), choose "Move Left" to go to Room A.
#    c. Display the percept, chosen action, and updated environment state.
# 5. Once both Room A and Room B are Clean, output "NoOp" and display the final environment state.
# 6. Stop.
# -----------------------------------------
