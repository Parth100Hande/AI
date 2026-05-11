# Magic Square Program

n = 3

magic_square = [[0 for _ in range(n)] for _ in range(n)]

num = 1
i = 0
j = n // 2

while num <= n * n:

    magic_square[i][j] = num

    num += 1

    new_i = (i - 1) % n
    new_j = (j + 1) % n

    if magic_square[new_i][new_j]:
        i = (i + 1) % n
    else:
        i = new_i
        j = new_j

print("Magic Square for n =", n)
print()

for row in magic_square:
    for value in row:
        print(value, end="\t")
    print()

print("\nMagic Constant =", n * (n * n + 1) // 2)
