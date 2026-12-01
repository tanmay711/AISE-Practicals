# Practical 6: Constraint Satisfaction Problem (CSP) - Map Coloring using Backtracking

n = int(input("Enter number of regions: "))
regions = [input(f"Enter region {i + 1}: ").strip() for i in range(n)]

graph = {region: [] for region in regions}
connections = int(input("Enter number of bordering connections: "))
print("Enter connections as: Region1 Region2")
for i in range(connections):
    a, b = input(f"Connection {i + 1}: ").split()
    graph[a].append(b)
    graph[b].append(a)

colors = input("Enter available colors separated by space (e.g. Red Green Blue): ").split()
assignment = {}


def is_safe(region, color):
    # Check that no adjacent region already has the same color
    for neighbor in graph[region]:
        if assignment.get(neighbor) == color:
            return False
    return True


def backtrack():
    # Base case: all regions are assigned a color
    if len(assignment) == n:
        return True

    # Select the next unassigned region
    for region in regions:
        if region not in assignment:
            break

    # Try assigning each color from the domain
    for color in colors:
        if is_safe(region, color):
            assignment[region] = color
            if backtrack():
                return True
            # Backtrack if this choice leads to failure
            del assignment[region]

    return False


if backtrack():
    print("\nMap Coloring Solution:")
    for region in regions:
        print(f"  {region} -> {assignment[region]}")
else:
    print("\nNo valid coloring solution exists.")


# -----------------------------------------
# ALGORITHM:
# 1. Start the program and initialize the CSP.
# 2. Define the map regions as variables and bordering connections as constraints.
# 3. Define the available colors as the domain of each variable.
# 4. Select an unassigned region (variable).
# 5. Try each color from the domain:
#    a. Check consistency (is_safe): verify no adjacent region has the same color.
#    b. If consistent, assign the color and recursively call backtrack().
#    c. If recursion fails, remove the assignment (backtrack) and try the next color.
# 6. Continue until all regions are assigned valid colors or no solution exists.
# 7. Display the assigned color for each region and stop.
# -----------------------------------------
