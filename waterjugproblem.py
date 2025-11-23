# Depth First Search for Water Jug Problem

# Each state is represented as (jug1, jug2)
def dfs(jug1, jug2, target):
    stack = []
    visited = set()

    stack.append((0, 0))  # Both jugs are initially empty

    print("Steps to reach the goal using DFS:\n")

    while stack:
        state = stack.pop()
        x, y = state

        if state in visited:
            continue

        print(f"Current State: ({x}, {y})")
        visited.add(state)

        # Goal check
        if x == target or y == target:
            print("\nGoal reached!")
            return

        # Possible next states
        next_states = []

        # Fill jug1 or jug2
        next_states.append((jug1, y))
        next_states.append((x, jug2))

        # Empty jug1 or jug2
        next_states.append((0, y))
        next_states.append((x, 0))

        # Pour jug1 -> jug2
        pour = min(x, jug2 - y)
        next_states.append((x - pour, y + pour))

        # Pour jug2 -> jug1
        pour = min(y, jug1 - x)
        next_states.append((x + pour, y - pour))

        for next_state in next_states:
            if next_state not in visited:
                stack.append(next_state)


# Example usage
jug1_capacity = 4
jug2_capacity = 3
target = 2

dfs(jug1_capacity, jug2_capacity, target)
