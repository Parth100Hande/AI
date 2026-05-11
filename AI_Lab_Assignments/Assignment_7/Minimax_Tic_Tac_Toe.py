# Tic Tac Toe using Minimax Algorithm

import math

board = [' ' for _ in range(9)]

# Winning combinations
wins = [

    [0,1,2],
    [3,4,5],
    [6,7,8],

    [0,3,6],
    [1,4,7],
    [2,5,8],

    [0,4,8],
    [2,4,6]
]

# Display Board
def print_board():

    print()

    print(board[0], "|", board[1], "|", board[2])
    print("---------")

    print(board[3], "|", board[4], "|", board[5])
    print("---------")

    print(board[6], "|", board[7], "|", board[8])

    print()


# Check Winner
def check_winner(player):

    for condition in wins:

        if all(board[i] == player for i in condition):
            return True

    return False


# Check Draw
def is_draw():
    return ' ' not in board


# Minimax Algorithm
def minimax(is_maximizing):

    # AI Wins
    if check_winner('O'):
        return 10

    # Human Wins
    if check_winner('X'):
        return -10

    # Draw
    if is_draw():
        return 0

    if is_maximizing:

        best_score = -math.inf

        for i in range(9):

            if board[i] == ' ':

                board[i] = 'O'

                score = minimax(False)

                board[i] = ' '

                best_score = max(best_score, score)

        return best_score

    else:

        best_score = math.inf

        for i in range(9):

            if board[i] == ' ':

                board[i] = 'X'

                score = minimax(True)

                board[i] = ' '

                best_score = min(best_score, score)

        return best_score


# Best Move for AI
def best_move():

    best_score = -math.inf
    move = -1

    for i in range(9):

        if board[i] == ' ':

            board[i] = 'O'

            score = minimax(False)

            board[i] = ' '

            if score > best_score:

                best_score = score
                move = i

    board[move] = 'O'


# Main Game Loop
while True:

    print_board()

    # Human Move
    pos = int(input("Enter position (1-9): ")) - 1

    if board[pos] != ' ':

        print("Position already filled!")
        continue

    board[pos] = 'X'

    if check_winner('X'):

        print_board()
        print("Human Wins!")
        break

    if is_draw():

        print_board()
        print("Match Draw!")
        break

    # AI Move
    best_move()

    if check_winner('O'):

        print_board()
        print("AI Wins!")
        break

    if is_draw():

        print_board()
        print("Match Draw!")
        break