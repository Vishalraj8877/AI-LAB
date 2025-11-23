from queue import PriorityQueue

# Count number of attacking pairs (Heuristic function)
def attacking_pairs(state):
    attacks = 0
    n = len(state)
    
    for i in range(n):
        for j in range(i + 1, n):
            # Same column
            if state[i] == state[j]:
                attacks += 1
            # Same diagonal
            if abs(state[i] - state[j]) == abs(i - j):
                attacks += 1
                
    return attacks

# A* Search for 8-Queens
def a_star_eight_queens():
    pq = PriorityQueue()
    pq.put((0, []))  # (f(n), state)
    
    while not pq.empty():
        f, state = pq.get()
        
        # If 8 queens placed
        if len(state) == 8:
            if attacking_pairs(state) == 0:
                print("\nSolution Found:")
                print(state)
                return state
        
        # Generate next states
        row = len(state)
        for col in range(8):
            new_state = state + [col]
            g = len(new_state)
            h = attacking_pairs(new_state)
            f_new = g + h
            pq.put((f_new, new_state))

    print("No solution found.")
    return None

# Run A* for 8 Queens
a_star_eight_queens()
