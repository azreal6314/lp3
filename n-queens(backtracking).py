def print_board(board, n):
    for i in range(n):
        for j in range(n):
            print("Q" if board[i][j] == 1 else ".", end=" ")
        print()


def is_safe(board, row, col, n):

    # Check upper column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve_n_queens(board, row, n):

    if row == n:
        return True

    for col in range(n):

        if is_safe(board, row, col, n):

            board[row][col] = 1

            if solve_n_queens(board, row + 1, n):
                return True

            # Backtracking
            board[row][col] = 0

    return False


# Main Program
n = int(input("Enter value of N: "))

board = [[0 for _ in range(n)] for _ in range(n)]

# Place first Queen
board[0][0] = 1

print("\nInitial Board:")
print_board(board, n)

if solve_n_queens(board, 1, n):
    print("\nFinal N-Queens Matrix:")
    print_board(board, n)
else:
    print("\nSolution does not exist.")