# Water Jug Problem using DFS

from collections import deque

jug1_capacity = 4
jug2_capacity = 3
target = 2

visited = set()

def dfs(state, path):

    if state in visited:
        return False

    visited.add(state)
    path.append(state)

    x, y = state

    # Goal condition
    if x == target or y == target:
        return True

    possible_moves = [

        # Fill Jug1
        (jug1_capacity, y),

        # Fill Jug2
        (x, jug2_capacity),

        # Empty Jug1
        (0, y),

        # Empty Jug2
        (x, 0),

        # Pour Jug1 -> Jug2
        (x - min(x, jug2_capacity - y),
         y + min(x, jug2_capacity - y)),

        # Pour Jug2 -> Jug1
        (x + min(y, jug1_capacity - x),
         y - min(y, jug1_capacity - x))
    ]

    for move in possible_moves:
        if dfs(move, path):
            return True

    path.pop()
    return False


path = []

if dfs((0, 0), path):

    print("Solution Found Using DFS:\n")

    for step in path:
        print(step)

else:
    print("No Solution Found")