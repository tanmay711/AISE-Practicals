# Practical 4: Greedy Best-First Search and A* Search

import heapq

# Weighted graph input
n = int(input("Enter number of vertices: "))
graph = {}
for i in range(n):
    node = input(f"Enter vertex {i + 1}: ").strip()
    graph[node] = []

e = int(input("Enter number of edges: "))
print("Enter edges as: source destination cost")
for i in range(e):
    u, v, w = input(f"Edge {i + 1}: ").split()
    w = int(w)
    graph[u].append((v, w))
    graph[v].append((u, w))

# Heuristic values h(n)
h = {}
print("Enter heuristic values:")
for node in graph:
    h[node] = int(input(f"  h({node}) = "))

start = input("Enter starting vertex: ").strip()
goal = input("Enter goal vertex: ").strip()


def greedy_bfs(start, goal):
    # Priority is based ONLY on heuristic h(n)
    pq = [(h[start], 0, start, [start])]
    visited = set()

    while pq:
        _, cost, node, path = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return path, cost

        for neighbor, weight in graph[node]:
            if neighbor not in visited:
                heapq.heappush(pq, (h[neighbor], cost + weight, neighbor, path + [neighbor]))
    return [], None


def a_star(start, goal):
    # Priority is based on f(n) = g(n) + h(n)
    pq = [(h[start], 0, start, [start])]
    best_g = {start: 0}

    while pq:
        f, g, node, path = heapq.heappop(pq)
        if g > best_g.get(node, float("inf")):
            continue

        if node == goal:
            return path, g

        for neighbor, weight in graph[node]:
            new_g = g + weight
            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                new_f = new_g + h[neighbor]
                heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))
    return [], None


g_path, g_cost = greedy_bfs(start, goal)
a_path, a_cost = a_star(start, goal)

print("\n--- Search Results ---")
print("Greedy Best-First Search:", " -> ".join(g_path) if g_path else "No path", "| Cost:", g_cost)
print("A* Search               :", " -> ".join(a_path) if a_path else "No path", "| Cost:", a_cost)

print("\nDifference:")
print("- Greedy BFS uses f(n) = h(n) only, so it is fast but NOT guaranteed to be optimal.")
print("- A* uses f(n) = g(n) + h(n), so it finds the optimal path when h(n) is admissible.")


# -----------------------------------------
# ALGORITHM:
# A. Greedy Best-First Search:
# 1. Start the program and initialize the graph with heuristic values h(n).
# 2. Insert the start node into a min-heap priority queue ordered by h(n) and create a visited set.
# 3. Extract the node with the minimum heuristic value h(n).
# 4. If it is the goal node, return the path and cost.
# 5. Otherwise mark it visited and push unvisited neighbors prioritized by h(neighbor).
#
# B. A* Search:
# 1. Initialize a priority queue with (h(start), 0, start, [start]) and best_g = {start: 0}.
# 2. Extract the node with the minimum f(n) = g(n) + h(n).
# 3. If it is the goal node, return the optimal path and total cost g(n).
# 4. For each neighbor, calculate new_g = g(node) + weight.
# 5. If new_g is smaller than best_g[neighbor], update best_g and push (new_g + h(neighbor), new_g, neighbor, path).
# 6. Repeat until the goal is reached or the queue is empty, then display both results and their difference.
# 7. Stop.
# -----------------------------------------
