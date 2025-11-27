mport random

# -------------------------------------------
# SIMPLE CHESS ENGINE (VERY BASIC RULES)
# -------------------------------------------

# Initial board setup
def create_board():
    return [
        ["r","n","b","q","k","b","n","r"],
        ["p","p","p","p","p","p","p","p"],
        [".",".",".",".",".",".",".","."],
        [".",".",".",".",".",".",".","."],
        [".",".",".",".",".",".",".","."],
        [".",".",".",".",".",".",".","."],
        ["P","P","P","P","P","P","P","P"],
        ["R","N","B","Q","K","B","N","R"]
    ]

def print_board(board):
    print("\n   a b c d e f g h")
    print("  -----------------")
    for i, row in enumerate(board):
        print(8-i, " ".join(row))
    print()

# Convert algebraic move (e2e4) to array indexes
def parse_move(move):
    start = move[:2]
    end = move[2:]

    s_col = ord(start[0]) - ord('a')
    s_row = 8 - int(start[1])

    e_col = ord(end[0]) - ord('a')
    e_row = 8 - int(end[1])

    return s_row, s_col, e_row, e_col

# Simple movement (no rule checking — everything is allowed)
def move_piece(board, move):
    s_row, s_col, e_row, e_col = parse_move(move)

    piece = board[s_row][s_col]
    if piece == ".":
        return False  # invalid: no piece there

    board[s_row][s_col] = "."
    board[e_row][e_col] = piece
    return True

# AI picks a random legal move (only by shape, not rules)
def get_random_ai_move(board):
    moves = []

    for r in range(8):
        for c in range(8):
            piece = board[r][c]

            if piece.islower():  # AI plays black
                # Try moving piece somewhere (VERY dumb AI)
                for r2 in range(8):
                    for c2 in range(8):
                        if (r, c) != (r2, c2):
                            moves.append((r, c, r2, c2))

    # Pick a random legal-like move
    if not moves:
        return None

    r, c, r2, c2 = random.choice(moves)

    move = (
        chr(c + ord('a')) + str(8 - r)
        + chr(c2 + ord('a')) + str(8 - r2)
    )
    return move

# -------------------------------------------
#               MAIN GAME
# -------------------------------------------

def main():
    board = create_board()

    print("=== SIMPLE CHESS VS AI ===")
    print_board(board)

    while True:
        # Player move
        move = input("Your move (e.g., e2e4 or quit): ")

        if move == "quit":
            break

        if len(move) != 4:
            print("Invalid format.")
            continue

        if not move_piece(board, move):
            print("Invalid move.")
            continue

        print_board(board)

        # AI move
        ai_move = get_random_ai_move(board)
        if ai_move is None:
            print("AI has no moves.")
            break

        move_piece(board, ai_move)
        print("AI move:", ai_move)
        print_board(board)


if __name__ == "__main__":
    main()
