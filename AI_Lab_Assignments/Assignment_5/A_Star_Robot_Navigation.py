# Robot Navigation using A*

from queue import PriorityQueue

grid = [
    ['S', '.', '.', '.', '.', '.'],
    ['.', '#', '#', '.', '.', '.'],
    ['.', '#', '.', '.', '.', '.'],
    ['.', '.', '.', '#', '.', '.'],
    ['.', '.', '#', '.', '.', '.'],
    ['.', '.', '.', '.', '.', 'G']
]

rows = len(grid)
cols = len(grid[0])

start = (0, 0)
goal = (5, 5)

def heuristic(x, y):
    return abs(goal[0] - x) + abs(goal[1] - y)

def a_star():

    pq = PriorityQueue()

    pq.put((0 + heuristic(*start), 0, start))

    visited = set()

    while not pq.empty():

        f, g, (x, y) = pq.get()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        print("Visited:", (x, y),
              "g =", g,
              "h =", heuristic(x, y),
              "f =", f)

        if (x, y) == goal:

            print("\nGoal Reached!")
            return

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if (0 <= nx < rows and
                0 <= ny < cols and
                grid[nx][ny] != '#' and
                (nx, ny) not in visited):

                g_new = g + 1
                h_new = heuristic(nx, ny)
                f_new = g_new + h_new

                pq.put((f_new, g_new, (nx, ny)))

a_star()