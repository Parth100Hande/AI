# A* Algorithm for 8 Puzzle

from queue import PriorityQueue
import copy

goal = [
    [1, 2, 3],
    [8, 0, 4],
    [7, 6, 5]
]

initial = [
    [2, 8, 3],
    [1, 6, 4],
    [7, 0, 5]
]

# Manhattan Distance
def heuristic(state):

    distance = 0

    for i in range(3):
        for j in range(3):

            value = state[i][j]

            if value != 0:

                for x in range(3):
                    for y in range(3):

                        if goal[x][y] == value:
                            distance += abs(x - i) + abs(y - j)

    return distance


def find_blank(state):

    for i in range(3):
        for j in range(3):

            if state[i][j] == 0:
                return i, j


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


def a_star():

    pq = PriorityQueue()

    pq.put((heuristic(initial), 0, initial))

    visited = set()

    while not pq.empty():

        f, g, current = pq.get()

        print("\nCurrent State:")

        for row in current:
            print(row)

        print("g(n) =", g)
        print("h(n) =", heuristic(current))
        print("f(n) =", f)

        if current == goal:

            print("\nGoal State Reached!")
            return

        visited.add(state_to_tuple(current))

        for neighbor in neighbors(current):

            if state_to_tuple(neighbor) not in visited:

                g_new = g + 1
                h_new = heuristic(neighbor)
                f_new = g_new + h_new

                pq.put((f_new, g_new, neighbor))

a_star()