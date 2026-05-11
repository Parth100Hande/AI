# Map Coloring Problem

regions = ['WA', 'NT', 'SA',
           'Q', 'NSW', 'V', 'T']

colors = ['Red', 'Green', 'Blue']

# Neighboring regions
neighbors = {

    'WA': ['NT', 'SA'],

    'NT': ['WA', 'SA', 'Q'],

    'SA': ['WA', 'NT', 'Q',
           'NSW', 'V'],

    'Q': ['NT', 'SA', 'NSW'],

    'NSW': ['SA', 'Q', 'V'],

    'V': ['SA', 'NSW'],

    'T': []
}

solution = {}

# Check if safe color assignment
def is_safe(region, color):

    for neighbor in neighbors[region]:

        if neighbor in solution and solution[neighbor] == color:
            return False

    return True


# Backtracking function
def solve(index):

    if index == len(regions):
        return True

    region = regions[index]

    for color in colors:

        if is_safe(region, color):

            solution[region] = color

            if solve(index + 1):
                return True

            del solution[region]

    return False


if solve(0):

    print("Map Coloring Solution:\n")

    for region in solution:

        print(region, "=", solution[region])

else:
    print("No Solution Found")