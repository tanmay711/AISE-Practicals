# Practical 2: BFS and DFS using Adjacency List

from collections import deque

# Build graph as an adjacency list from user input
n = int(input("Enter number of vertices: "))
graph = {}
for i in range(n):
    v = input(f"Enter vertex {i + 1}: ").strip()
    graph[v] = []

e = int(input("Enter number of edges: "))
print("Enter edges (e.g. A B):")
for i in range(e):
    u, v = input(f"Edge {i + 1}: ").split()
    graph[u].append(v)
    graph[v].append(u)  # Undirected graph


def bfs(start):
    visited = set([start])
    queue = deque([start])
    order = []

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def dfs(vertex, visited, order):
    visited.add(vertex)
    order.append(vertex)

    for neighbor in graph[vertex]:
        if neighbor not in visited:
            dfs(neighbor, visited, order)


start = input("\nEnter starting vertex: ").strip()

print("\nAdjacency List:", graph)
print("BFS Traversal :", " -> ".join(bfs(start)))

dfs_order = []
dfs(start, set(), dfs_order)
print("DFS Traversal :", " -> ".join(dfs_order))


# -----------------------------------------
# ALGORITHM:
# A. BFS Algorithm:
# 1. Start the program and represent the graph using an adjacency list.
# 2. Initialize a visited set and a FIFO queue.
# 3. Insert the starting vertex into the queue and mark it as visited.
# 4. While the queue is not empty:
#    a. Dequeue the front vertex and record it in the traversal order.
#    b. For each adjacent vertex, if it is unvisited, mark it visited and enqueue it.
# 5. Continue until all reachable vertices are explored.
#
# B. DFS Algorithm:
# 1. Initialize an empty visited set and select the starting vertex.
# 2. Mark the current vertex as visited and record it.
# 3. For each unvisited adjacent vertex, recursively call DFS.
# 4. Backtrack when no unvisited adjacent vertices remain until all reachable vertices are visited.
# 5. Display both BFS and DFS traversals and stop.
# -----------------------------------------
