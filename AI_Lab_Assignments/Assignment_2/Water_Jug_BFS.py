# Water Jug Problem using BFS

from collections import deque

jug1_capacity = 4
jug2_capacity = 3
target = 2

visited = set()

queue = deque()

# Initial State
queue.append(((0, 0), []))

visited.add((0, 0))

while queue:

    (x, y), path = queue.popleft()

    path = path + [(x, y)]

    # Goal condition
    if x == target or y == target:

        print("Solution Found Using BFS:\n")

        for step in path:
            print(step)

        break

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

        if move not in visited:

            visited.add(move)

            queue.append((move, path))