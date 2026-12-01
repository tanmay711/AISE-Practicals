"""
Practical 3: Uniform Cost Search (UCS)
Implements Uniform Cost Search using Python's heapq module (min-heap priority queue)
to find the least-cost path between a starting vertex and a goal vertex.
"""

import heapq


def build_weighted_graph():
    """Accept a weighted graph from the user and return it as an adjacency list."""
    graph = {}

    while True:
        try:
            num_vertices = int(input("Enter number of vertices: "))
            if num_vertices > 0:
                break
            print("Number of vertices must be positive.")
        except ValueError:
            print("Please enter a valid integer.")

    print("Enter vertex names (one per line):")
    for i in range(num_vertices):
        while True:
            vertex = input(f"  Vertex {i + 1}: ").strip()
            if vertex and vertex not in graph:
                graph[vertex] = []
                break
            print("Invalid or duplicate vertex name. Try again.")

    directed_choice = input("Is the graph directed? (y/n): ").strip().lower()
    is_directed = directed_choice == "y"

    while True:
        try:
            num_edges = int(input("Enter number of edges: "))
            if num_edges >= 0:
                break
            print("Number of edges cannot be negative.")
        except ValueError:
            print("Please enter a valid integer.")

    print("Enter weighted edges as 'source destination cost' (for example: A B 4):")
    for i in range(num_edges):
        while True:
            parts = input(f"  Edge {i + 1}: ").strip().split()
            if len(parts) != 3:
                print("Please enter source, destination, and non-negative cost.")
                continue
            u, v, cost_str = parts
            if u not in graph or v not in graph:
                print(f"Both vertices must exist in {list(graph.keys())}. Try again.")
                continue
            try:
                cost = float(cost_str)
                if cost.is_integer():
                    cost = int(cost)
                if cost < 0:
                    print("Edge cost must be non-negative for Uniform Cost Search.")
                    continue
            except ValueError:
                print("Cost must be a valid number.")
                continue

            graph[u].append((v, cost))
            if not is_directed and u != v:
                graph[v].append((u, cost))
            break

    return graph


def uniform_cost_search(graph, start, goal):
    """
    Find the least-cost path from start to goal using a min-heap priority queue.
    Returns (total_cost, path) or (None, []) if no path exists.
    """
    # Priority queue elements: (cumulative_cost, current_vertex, path_taken)
    priority_queue = [(0, start, [start])]
    visited = set()

    while priority_queue:
        # Pop the node with the smallest cumulative cost
        current_cost, current_node, path = heapq.heappop(priority_queue)

        # Skip if we have already finalized the minimum cost for this node
        if current_node in visited:
            continue

        visited.add(current_node)

        # Goal test is performed when the node is popped from the priority queue
        if current_node == goal:
            return current_cost, path

        # Expand neighbors and push updated cumulative costs into the min-heap
        for neighbor, edge_cost in graph.get(current_node, []):
            if neighbor not in visited:
                new_cost = current_cost + edge_cost
                heapq.heappush(priority_queue, (new_cost, neighbor, path + [neighbor]))

    return None, []


def main():
    print("=== Uniform Cost Search (UCS) using heapq ===")
    graph = build_weighted_graph()

    print("\nWeighted Graph (Adjacency List):")
    for vertex, edges in graph.items():
        print(f"  {vertex} -> {edges}")

    while True:
        start = input("\nEnter starting vertex: ").strip()
        if start in graph:
            break
        print(f"Invalid vertex. Choose from {list(graph.keys())}.")

    while True:
        goal = input("Enter goal vertex: ").strip()
        if goal in graph:
            break
        print(f"Invalid vertex. Choose from {list(graph.keys())}.")

    total_cost, path = uniform_cost_search(graph, start, goal)

    print("\n--- Uniform Cost Search Result ---")
    if path:
        print("Least-Cost Path:", " -> ".join(path))
        print("Total Minimum Cost:", total_cost)
    else:
        print(f"No path found from '{start}' to '{goal}'.")


if __name__ == "__main__":
    main()


# -----------------------------------------
# ALGORITHM:
# 1. Start the program.
# 2. Read the weighted graph (vertices, directed/undirected edges with non-negative costs)
#    from the user and store it as an adjacency list.
# 3. Read the starting vertex and goal vertex from the user.
# 4. Initialize a min-heap priority queue using heapq with (0, start, [start])
#    and create an empty visited set.
# 5. While the priority queue is not empty:
#    a. Pop the tuple (current_cost, current_node, path) with the smallest cumulative cost.
#    b. If current_node is already in visited, skip it and continue.
#    c. Mark current_node as visited.
#    d. If current_node equals goal, return current_cost and path and stop searching.
#    e. For each (neighbor, edge_cost) of current_node, if neighbor is not visited,
#       push (current_cost + edge_cost, neighbor, path + [neighbor]) into the priority queue.
# 6. If the priority queue becomes empty without reaching the goal, report that no path exists.
# 7. Display the least-cost path and total minimum cost.
# 8. Stop.
# -----------------------------------------
