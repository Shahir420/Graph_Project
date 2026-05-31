# GRAPH PROGRAM
# Reads a graph from a CSV file and calculates:
#  shortest paths
#  eccentricities
#  radius
#  diameter
#  center
#  Dijkstra shortest paths
from collections import deque
import heapq

# Read adjacency matrix from CSV file

with open("graph.csv", "r") as file:
    lines = file.readlines()

matrix = []

for line in lines:
    row = list(map(int, line.strip().split(";")))
    matrix.append(row)

# Convert adjacency matrix into adjacency list

graph = {}

letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for i in range(len(matrix)):

    node = letters[i]

    neighbors = []

    for j in range(len(matrix[i])):

        if matrix[i][j] == 1:
            neighbors.append(letters[j])

    graph[node] = neighbors

# Breadth First Search (BFS)
# Calculates shortest distances from one node

def bfs(graph, start):

    distances = {}

    for node in graph:
        distances[node] = -1

    distances[start] = 0
# Queue stores nodes that still need to be visited
    queue = deque([start])

    while queue:

        current = queue.popleft()
# Visit all neighboring nodes
        for neighbor in graph[current]:

            if distances[neighbor] == -1:

                distances[neighbor] = distances[current] + 1

                queue.append(neighbor)

    return distances

result = bfs(graph, "A")

print("Distances from node 0:")

for node in result:
    print("To", node, "=", result[node])

# Calculate eccentricities for all nodes
# Eccentricity = largest distance to another node

eccentricities = {}

for node in graph:

    distances = bfs(graph, node)

    eccentricity = max(distances.values())

    eccentricities[node] = eccentricity

print("\nEccentricities:")

for node in eccentricities:
    print("Node", node, "=", eccentricities[node])

# Calculate radius, diameter and center of graph

radius = min(eccentricities.values())

diameter = max(eccentricities.values())

center = []

for node in eccentricities:

    if eccentricities[node] == radius:
        center.append(node)

print("\nRadius =", radius)

print("Diameter =", diameter)

print("Center =", center)

# Dijkstra algorithm
# Calculates shortest paths using a priority queue

def dijkstra(graph, start):

    distances = {}

    for node in graph:
        distances[node] = float("inf")

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        for neighbor in graph[current_node]:

            distance = current_distance + 1

            if distance < distances[neighbor]:

                distances[neighbor] = distance

                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

# Dijkstra algorithm
# Calculates shortest paths using a priority queue

dijkstra_result = dijkstra(graph, "A")

print("\nDijkstra from A:")

for node in dijkstra_result:
    print(f"Distance to {node}: {result[node]}")