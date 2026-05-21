import math

def printBoard(board):
    print()
    for i in range(3):
        print(f"{board[i][0]} | {board[i][1]} | {board[i][2]}")
        if i < 2:
            print("--+---+--")
    print()

def evaluate(board):
    for row in board:
        if row[0] == row[1] == row[2]:
            if row[0] == "X":
                return 10
            elif row[0] == 'O':
                return -10
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col]:
            if board[0][col] == "X":
                return 10
            elif board[0][col] == "O":
                return -10
    if (board[0][0] == board[1][1] == board[2][2]) or (board[0][2] == board[1][1] == board[2][0]):
        if board[1][1] == "X":
            return 10
        elif board[1][1] == "O":
            return -10
    return 0

def moves_left(board):
    for row in board:
        if '_' in row:
            return True
    return False

def minimax(board, isMax):
    score = evaluate(board)
    if score == 10 or score == -10:
        return score
    if not moves_left(board):
        return 0
    if isMax:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == "_":
                    board[i][j] = "X"
                    best = max(best, minimax(board, False))
                    board[i][j] = '_'
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '_':
                    board[i][j] = 'O'
                    best = min(best, minimax(board, True))
                    board[i][j] = '_'
        return best
    
def best_move(board):
    move = (-1,-1)
    bestValue = math.inf
    for i in range(3):
        for j in range(3):
            if board[i][j] == '_':
                board[i][j] = 'O'
                moveValue = minimax(board, True)
                board[i][j] = '_'
                if moveValue < bestValue:
                    bestValue = moveValue
                    move = (i,j)
    return move

def play_game():
    board = [
        ['_','_', '_'],
        ['_','_', '_'],
        ['_','_', '_']
    ]
    print("TIC TAC TOE")
    print("You = X")
    print("AI = O")
    while moves_left(board) and evaluate(board) == 0:
        printBoard(board)
        pos = int(input("Enter position (1-9): "))
        row = (pos-1) // 3
        col = (pos-1) % 3

        if board[row][col] != '_':
            print("Cell Already Filled!")
            continue
        board[row][col] = "X"
        if evaluate(board) != 0 or not moves_left(board):
            break
        move = best_move(board)
        board[move[0]][move[1]] = "O"

    printBoard(board)
    score = evaluate(board)
    if score == 10:
        print("You Win!")
    elif score == -10:
        print("AI Wins!")
    else:
        print("Draw!")
play_game()