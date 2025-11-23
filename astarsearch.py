from queue import PriorityQueue

def a_star_search(graph, start, goal, heuristic):
    pq = PriorityQueue()
    pq.put((0, start))
    came_from = {start: None}
    g_score = {start: 0}

    while not pq.empty():
        current_cost, current_node = pq.get()

        if current_node == goal:
            print("\nGoal reached!")
            path = []
            while current_node:
                path.append(current_node)
                current_node = came_from[current_node]
            path.reverse()
            print("Path found by A*:", " → ".join(path))
            return

        for neighbor, cost in graph[current_node].items():
            tentative_g = g_score[current_node] + cost

            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic[neighbor]
                pq.put((f_score, neighbor))
                came_from[neighbor] = current_node

    print("No path found.")

# Example Graph
graph = {
    'A': {'B': 2, 'C': 4},
    'B': {'A': 2, 'C': 1, 'D': 7},
    'C': {'A': 4, 'B': 1, 'E': 3},
    'D': {'B': 7, 'E': 2, 'F': 3},
    'E': {'C': 3, 'D': 2, 'F': 5},
    'F': {'D': 3, 'E': 5}
}

# Heuristic (estimated cost to goal F)
heuristic = {
    'A': 10,
    'B': 8,
    'C': 5,
    'D': 7,
    'E': 3,
    'F': 0
}

# Run A* Search
a_star_search(graph, 'A', 'F', heuristic)
