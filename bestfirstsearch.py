import heapq

# State representation: (missionaries_left, cannibals_left, boat_position)
# boat_position: 1 -> left side, 0 -> right side

def is_valid(state):
    m_left, c_left, boat = state
    m_right = 3 - m_left
    c_right = 3 - c_left

    # Check for validity on both sides
    if (m_left < 0 or c_left < 0 or m_right < 0 or c_right < 0):
        return False
    if (m_left > 0 and m_left < c_left):  # More cannibals than missionaries (left)
        return False
    if (m_right > 0 and m_right < c_right):  # More cannibals than missionaries (right)
        return False
    return True

def heuristic(state):
    # Number of people left on the left side (we want this to be 0)
    return state[0] + state[1]

def best_first_search():
    start = (3, 3, 1)
    goal = (0, 0, 0)
    heap = []
    visited = set()
    heapq.heappush(heap, (heuristic(start), start, []))

    while heap:
        cost, state, path = heapq.heappop(heap)

        if state in visited:
            continue

        visited.add(state)
        path = path + [state]

        if state == goal:
            print("Solution found!\n")
            for step in path:
                print(step)
            return

        m_left, c_left, boat = state

        # Possible moves (M, C)
        moves = [(2, 0), (0, 2), (1, 1), (1, 0), (0, 1)]

        for m, c in moves:
            if boat == 1:  # Boat on left side -> move to right
                new_state = (m_left - m, c_left - c, 0)
            else:  # Boat on right side -> move to left
                new_state = (m_left + m, c_left + c, 1)

            if is_valid(new_state):
                heapq.heappush(heap, (heuristic(new_state), new_state, path))

    print("No solution found.")

# Run the Best First Search
best_first_search()
