"""
Practical 4: Greedy Best-First Search and A* Search
Implements both informed search algorithms using heuristic values h(n),
demonstrates shortest-path finding, and explains the difference between them.
"""

import heapq


def get_sample_data():
    """Return a built-in weighted graph, heuristics, start, and goal for quick testing."""
    graph = {
        "S": [("A", 1), ("B", 4)],
        "A": [("B", 2), ("C", 5), ("D", 12)],
        "B": [("C", 2)],
        "C": [("D", 3), ("G", 8)],
        "D": [("G", 2)],
        "G": [],
    }
    heuristics = {
        "S": 7,
        "A": 6,
        "B": 5,
        "C": 3,
        "D": 1,
        "G": 0,
    }
    return graph, heuristics, "S", "G"


def get_user_data():
    """Accept weighted graph, heuristic values, start, and goal from the user."""
    graph = {}
    heuristics = {}

    num_vertices = int(input("Enter number of vertices: "))
    print("Enter vertex names and their heuristic values h(n) (e.g., A 6):")
    for i in range(num_vertices):
        while True:
            parts = input(f"  Vertex {i + 1} (name h): ").strip().split()
            if len(parts) != 2:
                print("Enter vertex name and numeric heuristic separated by space.")
                continue
            name, h_str = parts
            try:
                h_val = float(h_str)
                if h_val.is_integer():
                    h_val = int(h_val)
            except ValueError:
                print("Heuristic must be a number.")
                continue
            graph[name] = []
            heuristics[name] = h_val
            break

    directed = input("Is the graph directed? (y/n): ").strip().lower() == "y"
    num_edges = int(input("Enter number of edges: "))
    print("Enter edges as 'source destination cost':")
    for i in range(num_edges):
        while True:
            parts = input(f"  Edge {i + 1}: ").strip().split()
            if len(parts) != 3:
                print("Enter source, destination, and cost.")
                continue
            u, v, c_str = parts
            if u not in graph or v not in graph:
                print(f"Vertices must be in {list(graph.keys())}.")
                continue
            try:
                cost = float(c_str)
                if cost.is_integer():
                    cost = int(cost)
                if cost < 0:
                    print("Edge cost must be non-negative.")
                    continue
            except ValueError:
                print("Cost must be a number.")
                continue
            graph[u].append((v, cost))
            if not directed and u != v:
                graph[v].append((u, cost))
            break

    start = input("Enter starting vertex: ").strip()
    goal = input("Enter goal vertex: ").strip()
    return graph, heuristics, start, goal


def greedy_best_first_search(graph, heuristics, start, goal):
    """
    Greedy Best-First Search:
    Expands the node that appears closest to the goal based ONLY on h(n).
    Evaluation function: f(n) = h(n)
    """
    # Priority queue items: (heuristic_value, actual_cost_so_far, current_node, path)
    pq = [(heuristics[start], 0, start, [start])]
    visited = set()

    while pq:
        _, g_cost, current, path = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            return path, g_cost

        for neighbor, weight in graph.get(current, []):
            if neighbor not in visited:
                heapq.heappush(
                    pq,
                    (heuristics[neighbor], g_cost + weight, neighbor, path + [neighbor]),
                )

    return [], None


def a_star_search(graph, heuristics, start, goal):
    """
    A* Search:
    Expands the node with the lowest combined cost f(n) = g(n) + h(n),
    where g(n) is the actual path cost from start and h(n) is the heuristic estimate.
    """
    # Priority queue items: (f_score, g_score, current_node, path)
    pq = [(heuristics[start], 0, start, [start])]
    best_g = {start: 0}

    while pq:
        f_cost, g_cost, current, path = heapq.heappop(pq)

        # Skip outdated queue entries if a cheaper path to current was already processed
        if g_cost > best_g.get(current, float("inf")):
            continue

        if current == goal:
            return path, g_cost

        for neighbor, weight in graph.get(current, []):
            new_g = g_cost + weight
            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                new_f = new_g + heuristics[neighbor]
                heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))

    return [], None


def print_comparison():
    """Display the key theoretical and practical differences between Greedy BFS and A*."""
    print("\n--- Difference Between Greedy Best-First Search and A* Search ---")
    print("1. Evaluation Function:")
    print("   - Greedy Best-First Search uses f(n) = h(n) (only estimated cost to goal).")
    print("   - A* Search uses f(n) = g(n) + h(n) (actual cost so far + estimated cost to goal).")
    print("2. Optimality:")
    print("   - Greedy Best-First Search is NOT guaranteed to find the shortest path.")
    print("   - A* Search IS optimal when the heuristic h(n) is admissible (never overestimates).")
    print("3. Completeness:")
    print("   - Greedy BFS can get stuck or take suboptimal detours; A* is complete on finite graphs.")
    print("4. Behavior:")
    print("   - Greedy BFS focuses purely on moving toward the goal quickly.")
    print("   - A* balances path cost already spent with estimated remaining cost.")


def main():
    print("=== Greedy Best-First Search and A* Search ===")
    print("1. Use Built-in Sample Graph")
    print("2. Enter Custom Graph and Heuristics")
    choice = input("Choose an option (1/2): ").strip()

    if choice == "2":
        graph, heuristics, start, goal = get_user_data()
    else:
        graph, heuristics, start, goal = get_sample_data()

    print("\nGraph Adjacency List:", graph)
    print("Heuristic Values h(n):", heuristics)
    print(f"Start: {start}, Goal: {goal}")

    greedy_path, greedy_cost = greedy_best_first_search(graph, heuristics, start, goal)
    astar_path, astar_cost = a_star_search(graph, heuristics, start, goal)

    print("\n--- Search Results ---")
    if greedy_path:
        print(f"Greedy Best-First Search Path : {' -> '.join(greedy_path)} (Total Cost: {greedy_cost})")
    else:
        print("Greedy Best-First Search      : No path found.")

    if astar_path:
        print(f"A* Search Path                : {' -> '.join(astar_path)} (Total Cost: {astar_cost})")
    else:
        print("A* Search                     : No path found.")

    print_comparison()


if __name__ == "__main__":
    main()


# -----------------------------------------
# ALGORITHM:
# 1. Start the program.
# 2. Load the weighted graph, heuristic values h(n), start node, and goal node.
# 3. Greedy Best-First Search:
#    a. Initialize a min-heap priority queue with (h(start), 0, start, [start]) and an empty visited set.
#    b. Pop the node with the lowest heuristic value h(n).
#    c. If it is the goal node, return the path and its actual cost.
#    d. Mark the node visited and push unvisited neighbors prioritized only by h(neighbor).
# 4. A* Search:
#    a. Initialize a min-heap priority queue with (h(start), 0, start, [start]) and a dictionary
#       best_g = {start: 0} to store the lowest known path cost g(n) for each node.
#    b. Pop the node with the smallest f(n) = g(n) + h(n).
#    c. If it is the goal node, return the optimal path and total cost g(n).
#    d. For each neighbor, compute new_g = g(current) + edge_weight. If new_g is smaller than
#       best_g[neighbor], update best_g[neighbor] and push (new_g + h(neighbor), new_g, neighbor, new_path).
# 5. Display both paths, their total costs, and the comparison between Greedy BFS and A*.
# 6. Stop.
# -----------------------------------------
