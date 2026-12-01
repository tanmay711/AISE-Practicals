"""
Practical 2: Breadth-First Search (BFS) and Depth-First Search (DFS)
Represents a graph using an adjacency list, accepts graph input from the user,
and performs both BFS and DFS traversals from a chosen starting vertex.
"""

from collections import deque


def build_graph_from_user():
    """Accept vertices and edges from the user and store them as an adjacency list."""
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

    print("Enter edges as 'source destination' (for example: A B):")
    for i in range(num_edges):
        while True:
            parts = input(f"  Edge {i + 1}: ").strip().split()
            if len(parts) != 2:
                print("Please enter exactly two vertex names separated by a space.")
                continue
            u, v = parts
            if u not in graph or v not in graph:
                print(f"Both vertices must exist in {list(graph.keys())}. Try again.")
                continue
            graph[u].append(v)
            if not is_directed and u != v:
                graph[v].append(u)
            break

    return graph


def bfs(graph, start_vertex):
    """Perform Breadth-First Search using a queue (FIFO) and return traversal order."""
    visited = set()
    queue = deque([start_vertex])
    visited.add(start_vertex)
    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        # Enqueue all unvisited neighbors of the current vertex
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order


def dfs(graph, current_vertex, visited=None, traversal_order=None):
    """Perform recursive Depth-First Search and return traversal order."""
    if visited is None:
        visited = set()
    if traversal_order is None:
        traversal_order = []

    visited.add(current_vertex)
    traversal_order.append(current_vertex)

    # Recursively visit each unvisited neighbor
    for neighbor in graph[current_vertex]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, traversal_order)

    return traversal_order


def main():
    print("=== Graph Traversal: BFS and DFS (Adjacency List) ===")
    graph = build_graph_from_user()

    print("\nAdjacency List Representation:")
    for vertex, neighbors in graph.items():
        print(f"  {vertex} -> {neighbors}")

    while True:
        start_vertex = input("\nEnter starting vertex for traversal: ").strip()
        if start_vertex in graph:
            break
        print(f"Vertex not found. Available vertices: {list(graph.keys())}")

    bfs_result = bfs(graph, start_vertex)
    dfs_result = dfs(graph, start_vertex)

    print("\n--- Traversal Results ---")
    print("BFS Traversal:", " -> ".join(bfs_result))
    print("DFS Traversal:", " -> ".join(dfs_result))


if __name__ == "__main__":
    main()


# -----------------------------------------
# ALGORITHM:
# 1. Start the program.
# 2. Read the number of vertices, vertex names, graph type (directed or undirected),
#    and edges from the user to build an adjacency list.
# 3. Read the starting vertex from the user.
# 4. For Breadth-First Search (BFS):
#    a. Create an empty visited set and a queue.
#    b. Insert the starting vertex into the queue and mark it as visited.
#    c. While the queue is not empty:
#       - Remove the front vertex from the queue and record it in the traversal list.
#       - For each neighbor of that vertex, if it is not visited, mark it visited and
#         insert it at the rear of the queue.
# 5. For Depth-First Search (DFS):
#    a. Create an empty visited set.
#    b. Mark the current vertex as visited and record it in the traversal list.
#    c. For each neighbor of the current vertex, if it is not visited, recursively call DFS.
# 6. Display the adjacency list, BFS traversal order, and DFS traversal order.
# 7. Stop.
# -----------------------------------------
