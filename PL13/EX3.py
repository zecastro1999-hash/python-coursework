matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

diag_sum = 0
for i in range(len(matrix)):
    diag_sum += matrix[i][i]

print(f"Diagonal sum: {diag_sum}")  # Output: Diagonal sum: 15
