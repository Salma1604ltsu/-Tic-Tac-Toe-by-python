"""Two-player terminal Tic-Tac-Toe."""
LINES = ("123", "456", "789", "147", "258", "369", "159", "357")


def display(board):
    for row in ("789", "456", "123"):
        print(" | ".join(board.get(cell, cell) for cell in row))


def game():
    board = {}
    while len(board) < 9:
        display(board)
        turn = "XO"[len(board) % 2]
        move = input(f"{turn}, choose an open square (1-9): ").strip()
        if len(move) != 1 or move not in "123456789" or move in board:
            print("Choose an unused number from 1 to 9.")
            continue
        board[move] = turn
        if any(all(board.get(cell) == turn for cell in line) for line in LINES):
            display(board)
            print(f"{turn} won!")
            return turn
    display(board)
    print("It's a tie!")


if __name__ == "__main__":
    while True:
        game()
        if input("Play again? (y/n) ").strip().lower() not in ("y", "yes"):
            break
