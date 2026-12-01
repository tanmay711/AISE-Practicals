# Practical 3: Uniform Cost Search (UCS) using heapq

import heapq

# Build weighted graph as an adjacency list
n = int(input("Enter number of vertices: "))
graph = {}
for i in range(n):
    v = input(f"Enter vertex {i + 1}: ").strip()
    graph[v] = []

e = int(input("Enter number of edges: "))
print("Enter edges as: source destination cost")
for i in range(e):
    u, v, cost = input(f"Edge {i + 1}: ").split()
    cost = int(cost)
    graph[u].append((v, cost))
    graph[v].append((u, cost))  # Undirected weighted graph

start = input("Enter starting vertex: ").strip()
goal = input("Enter goal vertex: ").strip()


def uniform_cost_search(start, goal):
    # Min-heap priority queue: (cumulative_cost, node, path)
    pq = [(0, start, [start])]
    best_cost = {start: 0}

    while pq:
        cost, node, path = heapq.heappop(pq)

        if cost > best_cost.get(node, float("inf")):
            continue

        if node == goal:
            return cost, path

        for neighbor, edge_cost in graph[node]:
            new_cost = cost + edge_cost
            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))

    return None, []


total_cost, path = uniform_cost_search(start, goal)

if path:
    print("\nLeast-Cost Path:", " -> ".join(path))
    print("Total Cost     :", total_cost)
else:
    print("\nNo path found between start and goal.")


# -----------------------------------------
# ALGORITHM:
# 1. Start the program and initialize a weighted graph using an adjacency list.
# 2. Initialize a min-heap priority queue using heapq and insert (0, start, [start]).
# 3. Maintain a cost dictionary (best_cost) to store the minimum cost to reach each node.
# 4. Extract the node with the minimum cumulative path cost from the priority queue.
# 5. If the extracted node is the goal node, return the path and total cost.
# 6. Otherwise, expand the current node and compute new_cost for each neighbor.
# 7. If new_cost is lower than the stored cost for that neighbor, update best_cost
#    and push (new_cost, neighbor, path + [neighbor]) into the priority queue.
# 8. Repeat until the goal is reached or the priority queue becomes empty.
# 9. Display the least-cost path and total cost, then stop.
# -----------------------------------------
