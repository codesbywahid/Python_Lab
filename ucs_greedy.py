graph = {
    'S': {'A': 4, 'B': 2},
    'A': {'C': 5, 'D': 10},
    'B': {'A': 1, 'D': 8},
    'C': {'G': 3},
    'D': {'G': 2},
    'G': {}
}
heuristic = {
    'S': 7,
    'A': 6,
    'B': 5,
    'C': 3,
    'D': 2,
    'G': 0
}

import heapq

def ucs(start, goal):
    pq = [(0, start, [start])]
    visited = set()
    while pq:
        cost, node, path = heapq.heappop(pq)
        if node == goal:
            return path, cost
        if node in visited:
            continue
        visited.add(node)
        for neighbor, weight in graph[node].items():
            if neighbor not in visited:
                heapq.heappush(pq, (cost + weight, neighbor, path + [neighbor]))


def greedy(start, goal):
    pq = [(heuristic[start], start, [start], 0)]
    visited = set()
    while pq:
        h, node, path, cost = heapq.heappop(pq)
        if node == goal:
            return path, cost
        if node in visited:
            continue
        visited.add(node)
        for neighbor, weight in graph[node].items():
            if neighbor not in visited:
                heapq.heappush(pq, (heuristic[neighbor], neighbor, path + [neighbor], cost + weight))

print("1. UCS")
print("2. GFS")
print("3. Exit")
choice = input("Enter choice: ")

if choice == '1':
    path, cost = ucs('S', 'G')
    print("UCS Route:", " -> ".join(path), "| Cost:", cost)
elif choice == '2':
    path, cost = greedy('S', 'G')
    print("Greedy Route:", " -> ".join(path), "| Cost:", cost)
else:
    print("Exiting...")