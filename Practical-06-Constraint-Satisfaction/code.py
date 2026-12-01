"""
Practical 6: Constraint Satisfaction Problem (CSP) - Map Coloring
Solves the Map Coloring problem using Backtracking Search,
ensuring no two adjacent regions are assigned the same color.
"""


def get_australia_map():
    """Return the classic Australia Map Coloring CSP instance."""
    regions = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
    neighbors = {
        "WA": ["NT", "SA"],
        "NT": ["WA", "SA", "Q"],
        "SA": ["WA", "NT", "Q", "NSW", "V"],
        "Q": ["NT", "SA", "NSW"],
        "NSW": ["Q", "SA", "V"],
        "V": ["SA", "NSW"],
        "T": [],
    }
    colors = ["Red", "Green", "Blue"]
    return regions, neighbors, colors


def get_custom_map():
    """Accept custom regions, adjacency constraints, and available colors from the user."""
    regions = []
    neighbors = {}

    num_regions = int(input("Enter number of regions: "))
    print("Enter region names:")
    for i in range(num_regions):
        while True:
            name = input(f"  Region {i + 1}: ").strip()
            if name and name not in neighbors:
                regions.append(name)
                neighbors[name] = []
                break
            print("Invalid or duplicate region name.")

    num_edges = int(input("Enter number of bordering region pairs: "))
    print("Enter adjacent region pairs (e.g., WA NT):")
    for i in range(num_edges):
        while True:
            parts = input(f"  Border {i + 1}: ").strip().split()
            if len(parts) != 2:
                print("Enter exactly two region names separated by space.")
                continue
            r1, r2 = parts
            if r1 not in neighbors or r2 not in neighbors or r1 == r2:
                print(f"Regions must be distinct and in {regions}.")
                continue
            if r2 not in neighbors[r1]:
                neighbors[r1].append(r2)
            if r1 not in neighbors[r2]:
                neighbors[r2].append(r1)
            break

    raw_colors = input("Enter available colors separated by spaces (e.g., Red Green Blue): ").strip()
    colors = raw_colors.split() if raw_colors else ["Red", "Green", "Blue"]
    return regions, neighbors, colors


def is_consistent(region, color, assignment, neighbors):
    """Check whether assigning 'color' to 'region' violates any neighbor constraint."""
    for adjacent_region in neighbors[region]:
        if assignment.get(adjacent_region) == color:
            return False
    return True


def select_unassigned_region(regions, assignment):
    """Return the next region that does not yet have an assigned color."""
    for region in regions:
        if region not in assignment:
            return region
    return None


def backtrack_map_coloring(assignment, regions, neighbors, colors):
    """Recursive Backtracking Search to assign valid colors to all regions."""
    # Base case: all regions are assigned a color
    if len(assignment) == len(regions):
        return assignment

    region = select_unassigned_region(regions, assignment)

    for color in colors:
        if is_consistent(region, color, assignment, neighbors):
            assignment[region] = color
            result = backtrack_map_coloring(assignment, regions, neighbors, colors)
            if result is not None:
                return result
            # Backtrack: remove assignment if it leads to a dead end
            del assignment[region]

    return None


def verify_solution(assignment, neighbors):
    """Verify that no two neighboring regions have the same color."""
    for region, adj_list in neighbors.items():
        for neighbor in adj_list:
            if assignment[region] == assignment[neighbor]:
                return False
    return True


def main():
    print("=== Constraint Satisfaction Problem (CSP): Map Coloring ===")
    print("1. Use Australia Map Coloring Example (7 regions, 3 colors)")
    print("2. Enter Custom Map Regions and Constraints")
    choice = input("Choose an option (1/2): ").strip()

    if choice == "2":
        regions, neighbors, colors = get_custom_map()
    else:
        regions, neighbors, colors = get_australia_map()

    print("\nRegions  :", regions)
    print("Colors   :", colors)
    print("Neighbors:", neighbors)

    solution = backtrack_map_coloring({}, regions, neighbors, colors)

    print("\n--- Map Coloring Solution ---")
    if solution is not None:
        for region in regions:
            print(f"  Region {region:<6} -> {solution[region]}")
        is_valid = verify_solution(solution, neighbors)
        print("\nConstraint Check Passed:", is_valid)
    else:
        print("No valid coloring exists with the given number of colors.")


if __name__ == "__main__":
    main()


# -----------------------------------------
# ALGORITHM:
# 1. Start the program.
# 2. Define the CSP components:
#    - Variables: the list of map regions.
#    - Domain: the list of available colors.
#    - Constraints: adjacent regions must not share the same color.
# 3. Start with an empty assignment dictionary.
# 4. Call the recursive backtracking function:
#    a. If all regions are assigned a color, return the complete assignment.
#    b. Select the next unassigned region.
#    c. Try each color from the domain:
#       - Check consistency: verify that no neighboring region already has this color.
#       - If consistent, assign the color to the region and recursively solve for the rest.
#       - If the recursive call succeeds, return the solution.
#       - Otherwise, remove the color (backtrack) and try the next color.
#    d. If no color works for the region, return None to backtrack further.
# 5. Display the assigned color for each region and verify all constraints.
# 6. Stop.
# -----------------------------------------
