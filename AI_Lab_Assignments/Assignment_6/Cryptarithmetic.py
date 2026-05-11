# Cryptarithmetic Problem
# SEND + MORE = MONEY

from itertools import permutations

letters = ('S', 'E', 'N', 'D',
           'M', 'O', 'R', 'Y')

digits = range(10)

for perm in permutations(digits, len(letters)):

    S, E, N, D, M, O, R, Y = perm

    # Leading digit cannot be zero
    if S == 0 or M == 0:
        continue

    SEND = 1000*S + 100*E + 10*N + D
    MORE = 1000*M + 100*O + 10*R + E
    MONEY = 10000*M + 1000*O + 100*N + 10*E + Y

    if SEND + MORE == MONEY:

        print("Solution Found:\n")

        print(" SEND =", SEND)
        print("+MORE =", MORE)
        print("----------------")
        print("MONEY =", MONEY)

        print("\nDigit Assignment:")

        print("S =", S)
        print("E =", E)
        print("N =", N)
        print("D =", D)
        print("M =", M)
        print("O =", O)
        print("R =", R)
        print("Y =", Y)

        break