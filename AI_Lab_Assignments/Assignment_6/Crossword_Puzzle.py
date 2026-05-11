# Simple Crossword Puzzle

grid = [
    ['_', '_', '_', '_', '_'],
    ['_', '_', '_', '_', '_'],
    ['_', '_', '_', '_', '_'],
    ['_', '_', '_', '_', '_'],
    ['_', '_', '_', '_', '_']
]

words = ["HEART", "CRANE", "STING"]

# Place words horizontally
for i in range(len(words)):

    word = words[i]

    for j in range(len(word)):

        grid[i * 2][j] = word[j]

print("Crossword Grid:\n")

for row in grid:

    for ch in row:
        print(ch, end=" ")

    print()