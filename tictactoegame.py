import math

# Display the board
def print_board(board):
    for row in range(3):
        print(board[row*3], board[row*3+1], board[row*3+2])
    print()

# Check for winner
def check_winner(board, player):
    win_states = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]

    for state in win_states:
        if board[state[0]] == board[state[1]] == board[state[2]] == player:
            return True
    return False

# Check if board is full
def is_full(board):
    return all(cell != '_' for cell in board)

# Minimax algorithm
def minimax(board, depth, is_maximizing):
    # If AI wins
    if check_winner(board, 'O'):
        return 1
    
    # If human wins
    if check_winner(board, 'X'):
        return -1
    
    # If tie
    if is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == '_':
                board[i] = 'O'
                score = minimax(board, depth + 1, False)
                board[i] = '_'
                best_score = max(best_score, score)

        return best_score
    
    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == '_':
                board[i] = 'X'
                score = minimax(board, depth + 1, True)
                board[i] = '_'
                best_score = min(best_score, score)

        return best_score

# AI move using minimax
def best_move(board):
    best_score = -math.inf
    move = None

    for i in range(9):
        if board[i] == '_':
            board[i] = 'O'
            score = minimax(board, 0, False)
            board[i] = '_'

            if score > best_score:
                best_score = score
                move = i

    return move

# Game function
def play_game():
    board = ['_']*9
    print("Tic Tac Toe Game (You = X, AI = O)\n")
    print_board(board)

    while True:
        # Human move
        user = int(input("Enter your move (0-8): "))
        if board[user] != '_':
            print("Invalid move. Try again.")
            continue

        board[user] = 'X'
        print_board(board)

        if check_winner(board, 'X'):
            print("🎉 You win!")
            break

        if is_full(board):
            print("It's a draw!")
            break

        # AI move
        print("AI is thinking...")
        ai = best_move(board)
        board[ai] = 'O'
        print_board(board)

        if check_winner(board, 'O'):
            print("🤖 AI wins!")
            break

        if is_full(board):
            print("It's a draw!")
            break

# Run the game
play_game()
