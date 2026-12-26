board = [" "] * 9

def print_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_winner(board, player):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],   # columns
        [0, 4, 8], [2, 4, 6]               # diagonals
    ]
    for a, b, c in wins:
        if board[a] == player and board[b] == player and board[c] == player:
            return True
    return False

def is_draw(board):
    return " " not in board

def player_move(board, player):
    while True:
        move = input("Choose a box (1-9): ")
        if move in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            index = int(move) - 1
            if board[index] == " ":
                board[index] = player
                return
        print("Invalid move, try again.")

def minimax(board, is_computer_turn, alpha, beta):
    if check_winner(board, "O"):
        return 1
    if check_winner(board, "X"):
        return -1
    if is_draw(board):
        return 0

    if is_computer_turn:
        best = -2
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False, alpha, beta)
                board[i] = " "
                best = max(best, score)
                alpha = max(alpha, best)
                if alpha >= beta:
                    break       # pruning
        return best

    else:
        best = 2
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True, alpha, beta)
                board[i] = " "
                best = min(best, score)
                beta = min(beta, best)
                if alpha >= beta:
                    break       # pruning
        return best

def computer_move(board):
    best_score = -2
    best_index = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False, best_score, 2)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_index = i

    board[best_index] = "O"
    print("Computer chose box", best_index + 1)

