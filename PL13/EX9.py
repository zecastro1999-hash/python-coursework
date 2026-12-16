def check_winner(board):
    # Verificar linhas e colunas
    for i in range(3):
        if board[i][0] in ("X", "O") and board[i][0] == board[i][1] == board[i][2]:
            return f"Winner: {board[i][0]}"
        if board[0][i] in ("X", "O") and board[0][i] == board[1][i] == board[2][i]:
            return f"Winner: {board[0][i]}"

    # Verificar diagonais
    if board[0][0] in ("X", "O") and board[0][0] == board[1][1] == board[2][2]:
        return f"Winner: {board[0][0]}"
    if board[0][2] in ("X", "O") and board[0][2] == board[1][1] == board[2][0]:
        return f"Winner: {board[0][2]}"

    return "No winner yet"


board = [
    ["X", "O", "X"],
    ["O", "X", ""],
    ["O", "", "X"],
]

print(check_winner(board))  # Expected Output: Winner: X
