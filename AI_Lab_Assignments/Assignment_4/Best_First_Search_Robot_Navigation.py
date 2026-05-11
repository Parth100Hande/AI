# Robot Navigation using Best First Search

from queue import PriorityQueue

grid = [
    ['S', '.', '.', '.', '.'],
    ['.', '#', '.', '.', '.'],
    ['.', '.', '.', '#', '.'],
    ['.', '.', '.', '.', 'G'],
    ['.', '.', '.', '.', '.']
]

rows = len(grid)
cols = len(grid[0])

start = (0, 0)
goal = (3, 4)

# Manhattan Distance Heuristic
def heuristic(x, y):
    return abs(x - goal[0]) + abs(y - goal[1])

def best_first_search():

    pq = PriorityQueue()

    pq.put((heuristic(*start), start))

    visited = set()

    while not pq.empty():

        h, (x, y) = pq.get()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        print("Visited:", (x, y))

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

                pq.put((heuristic(nx, ny), (nx, ny)))

best_first_search()