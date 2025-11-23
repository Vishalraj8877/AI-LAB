from collections import deque

def bfs(graph, start):
    visited = set()       # to keep track of visited nodes
    queue = deque([start])  # initialize queue with the starting node

    while queue:
        vertex = queue.popleft()  # dequeue
        if vertex not in visited:
            print(vertex, end="->")   # process the node
            visited.add(vertex)
            
            # add unvisited neighbors to queue
            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    queue.append(neighbor)

# Example graph represented as adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

print("BFS traversal starting from node A:")
bfs(graph, 'A')
