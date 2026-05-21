# Experiment 8: Tic-Tac-Toe using Minimax

---

## Algorithm

```
Experiment 8: Tic-Tac-Toe using Minimax
Objective: Implement Tic-Tac-Toe using the Minimax adversarial search algorithm. The human plays X and the AI plays O.

Input: Player's chosen board position (1–9) at each turn
Output: Board state displayed after each move, Final game result — Player Wins, AI Wins, or Draw


1. Start.
2. Initialize a 3x3 board with all cells set to '_' (empty).
3. Define evaluate(board):
   a. Check all rows, columns, and both diagonals.
   b. Return +10 if X has three in a row, -10 if O has three in a row, 0 otherwise.
4. Define moves_left(board): return True if any cell contains '_', else False.
5. Define minimax(board, isMax):
   a. Compute score = evaluate(board). If score is +10 or -10, return it.
   b. If no moves are left, return 0 (draw).
   c. If isMax (X's turn):
      - Try every empty cell, place X, recurse with isMax=False.
      - Return the maximum score found.
   d. Else (O's turn):
      - Try every empty cell, place O, recurse with isMax=True.
      - Return the minimum score found.
   e. Restore the cell after each recursive call.
6. Define best_move(board):
   a. For every empty cell, place O and call minimax(board, True).
   b. Return the cell (row, col) that yields the minimum score.
7. Game loop — repeat while the board has moves left and no winner:
   a. Display the current board.
   b. Read the human's move (1–9) and map to (row, col).
   c. If the cell is already taken, prompt again.
   d. Place X on the chosen cell.
   e. If the game is over (X wins or board full), break.
   f. Compute the AI's best move and place O.
8. Display the final board.
9. Evaluate the final board and print the result: "You Win!", "AI Wins!", or "Draw!".
10. Stop.
```

---

## Code

```python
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
```

---

## Output

```
TIC TAC TOE
You = X
AI = O

_ | _ | _
--+---+--
_ | _ | _
--+---+--
_ | _ | _

Enter position (1-9): 1

X | _ | _
--+---+--
_ | O | _
--+---+--
_ | _ | _

Enter position (1-9): 2

X | X | O
--+---+--
_ | O | _
--+---+--
_ | _ | _

Enter position (1-9): 4

X | X | O
--+---+--
X | O | _
--+---+--
O | _ | _

AI Wins!
```
