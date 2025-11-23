# AO* Algorithm Implementation

class Graph:
    def __init__(self):
        self.graph = {}
        self.h = {}
        self.solution = {}

    def add_heuristic(self, h):
        self.h = h

    def add_edges(self, edges):
        self.graph = edges

    def get_neighbors(self, node):
        return self.graph.get(node, [])

    def get_heuristic(self, node):
        return self.h[node]

    def update_heuristic(self, node, cost):
        self.h[node] = cost

    def ao_star(self, node):
        print(f"Processing Node: {node}")
        if node not in self.graph or len(self.graph[node]) == 0:
            return self.h[node]

        min_cost = float('inf')
        best_child = None

        for children in self.graph[node]:
            cost = 0
            for child in children:
                cost += self.h[child]
            if cost < min_cost:
                min_cost = cost
                best_child = children

        self.update_heuristic(node, min_cost)
        self.solution[node] = best_child

        # Recursively apply AO* on best child nodes
        for child in best_child:
            self.ao_star(child)

        return self.h[node]

    def print_solution(self):
        print("\nSolution Graph (AO*):")
        for key, value in self.solution.items():
            print(f"{key} → {value}")


# Example AND-OR Graph
edges = {
    'A': [['B', 'C'], ['D']],  # A → AND(B,C) or OR(D)
    'B': [['E', 'F']],
    'C': [['G']],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

# Heuristic values
heuristic = {
    'A': 10,
    'B': 4,
    'C': 3,
    'D': 2,
    'E': 2,
    'F': 3,
    'G': 1
}

# Run AO* Search
g = Graph()
g.add_edges(edges)
g.add_heuristic(heuristic)
g.ao_star('A')
g.print_solution()
