# 8 Puzzle using Best First Search

from queue import PriorityQueue
import copy

goal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

initial = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

# Heuristic Function
def heuristic(state):

    count = 0

    for i in range(3):
        for j in range(3):

            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1

    return count


# Find blank tile
def find_blank(state):

    for i in range(3):
        for j in range(3):

            if state[i][j] == 0:
                return i, j


# Generate neighbors
def neighbors(state):

    x, y = find_blank(state)

    moves = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    result = []

    for dx, dy in moves:

        nx = x + dx
        ny = y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:

            new_state = copy.deepcopy(state)

            new_state[x][y], new_state[nx][ny] = \
                new_state[nx][ny], new_state[x][y]

            result.append(new_state)

    return result


def state_to_tuple(state):
    return tuple(tuple(row) for row in state)


def best_first_search():

    pq = PriorityQueue()

    pq.put((heuristic(initial), initial))

    visited = set()

    while not pq.empty():

        h, current = pq.get()

        print("\nCurrent State:")

        for row in current:
            print(row)

        print("Heuristic:", h)

        if current == goal:
            print("\nGoal State Reached!")
            return

        visited.add(state_to_tuple(current))

        for neighbor in neighbors(current):

            if state_to_tuple(neighbor) not in visited:

                pq.put((heuristic(neighbor), neighbor))


best_first_search()