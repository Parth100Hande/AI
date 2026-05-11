# A* for Cities Shortest Path

from queue import PriorityQueue

graph = {

    'Arad': [('Zerind', 75),
             ('Sibiu', 140),
             ('Timisoara', 118)],

    'Zerind': [('Oradea', 71)],

    'Oradea': [('Sibiu', 151)],

    'Sibiu': [('Fagaras', 99),
              ('Rimnicu', 80)],

    'Fagaras': [('Bucharest', 211)],

    'Rimnicu': [('Pitesti', 97)],

    'Pitesti': [('Bucharest', 101)],

    'Timisoara': [],

    'Bucharest': []
}

heuristic = {

    'Arad': 366,
    'Zerind': 374,
    'Oradea': 380,
    'Sibiu': 253,
    'Fagaras': 176,
    'Rimnicu': 193,
    'Pitesti': 100,
    'Timisoara': 329,
    'Bucharest': 0
}

def a_star(start, goal):

    pq = PriorityQueue()

    pq.put((heuristic[start], 0, start, [start]))

    visited = set()

    while not pq.empty():

        f, g, current, path = pq.get()

        print("Visited:", current,
              "g =", g,
              "h =", heuristic[current],
              "f =", f)

        if current == goal:

            print("\nShortest Path Found:")
            print(" -> ".join(path))

            print("Total Cost =", g)
            return

        visited.add(current)

        for neighbor, cost in graph[current]:

            if neighbor not in visited:

                g_new = g + cost
                h_new = heuristic[neighbor]
                f_new = g_new + h_new

                pq.put((f_new,
                        g_new,
                        neighbor,
                        path + [neighbor]))

a_star('Arad', 'Bucharest')