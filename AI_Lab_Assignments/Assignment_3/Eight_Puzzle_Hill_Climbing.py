# 8 Puzzle Problem using Hill Climbing

import copy

# Goal State
goal_state = [
    [1, 2, 3],
    [5, 8, 6],
    [0, 7, 4]
]

# Initial State
initial_state = [
    [1, 2, 3],
    [5, 6, 0],
    [7, 8, 4]
]

# Function to calculate heuristic
def heuristic(state):

    misplaced = 0

    for i in range(3):
        for j in range(3):

            if state[i][j] != 0 and state[i][j] != goal_state[i][j]:
                misplaced += 1

    return misplaced


# Function to find blank position
def find_blank(state):

    for i in range(3):
        for j in range(3):

            if state[i][j] == 0:
                return i, j


# Function to generate neighbors
def generate_neighbors(state):

    neighbors = []

    x, y = find_blank(state)

    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dx, dy in moves:

        nx = x + dx
        ny = y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:

            new_state = copy.deepcopy(state)

            # Swap blank tile
            new_state[x][y], new_state[nx][ny] = \
                new_state[nx][ny], new_state[x][y]

            neighbors.append(new_state)

    return neighbors


# Hill Climbing Algorithm
def hill_climbing(initial):

    current = initial

    while True:

        print("\nCurrent State:")

        for row in current:
            print(row)

        h_current = heuristic(current)

        print("Heuristic Value:", h_current)

        # Goal Check
        if h_current == 0:
            print("\nGoal State Reached!")
            return

        neighbors = generate_neighbors(current)

        best_neighbor = None
        best_h = 999

        for neighbor in neighbors:

            h = heuristic(neighbor)

            if h < best_h:
                best_h = h
                best_neighbor = neighbor

        # If no improvement
        if best_h >= h_current:

            print("\nReached Local Optimum!")
            return

        current = best_neighbor


# Run Program
hill_climbing(initial_state)