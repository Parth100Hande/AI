# Best First Search using Priority Queue

from queue import PriorityQueue

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('D', 5), ('E', 1)],
    'C': [('F', 3), ('G', 6)],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

# Heuristic values
heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 5,
    'E': 4,
    'F': 1,
    'G': 0
}

def best_first_search(start, goal):

    visited = set()

    pq = PriorityQueue()

    pq.put((heuristic[start], start))

    while not pq.empty():

        h, current = pq.get()

        print("Visited Node:", current)

        if current == goal:
            print("\nGoal Reached!")
            return

        visited.add(current)

        for neighbor, cost in graph[current]:

            if neighbor not in visited:
                pq.put((heuristic[neighbor], neighbor))


best_first_search('A', 'G')