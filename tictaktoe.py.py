import math

board = [' ' for _ in range(9)]

def print_board():
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6: print("-----------")

def is_winner(b, p):
    win_states = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    return any(b[s[0]] == b[s[1]] == b[s[2]] == p for s in win_states)

def get_empty_cells(state):
    return [i for i, cell in enumerate(state) if cell == ' ']

def minimax(state, depth, is_maximizing):
    if is_winner(state, 'O'): return 10 - depth
    if is_winner(state, 'X'): return depth - 10
    if not get_empty_cells(state): return 0

    if is_maximizing:
        best_score = -math.inf
        for cell in get_empty_cells(state):
            state[cell] = 'O'
            score = minimax(state, depth + 1, False)
            state[cell] = ' '
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for cell in get_empty_cells(state):
            state[cell] = 'X'
            score = minimax(state, depth + 1, True)
            state[cell] = ' '
            best_score = min(score, best_score)
        return best_score

def ai_move():
    best_score = -math.inf
    move = None
    for cell in get_empty_cells(board):
        board[cell] = 'O'
        score = minimax(board, 0, False)
        board[cell] = ' '
        if score > best_score:
            best_score = score
            move = cell
    board[move] = 'O'

def play():
    print("Tic-Tac-Toe: Human (X) vs AI (O)")
    while ' ' in board:
        print_board()
        try:
            move = int(input("Enter move (0-8): "))
            if board[move] != ' ': continue
            board[move] = 'X'
        except (ValueError, IndexError): continue

        if is_winner(board, 'X'):
            print_board(); print("Wait... you won? (Impossible!)"); break
        if ' ' not in board: break

        ai_move()
        if is_winner(board, 'O'):
            print_board(); print("AI Wins!"); break
    else:
        print_board(); print("It's a Draw!")

if __name__ == "__main__":
    play()