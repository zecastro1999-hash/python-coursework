def transpose(matrix):
    if len(matrix) == 0:
        return []
    rows = len(matrix)
    cols = len(matrix[0])
    transposed = []
    for c in range(cols):
        new_row = []
        for r in range(rows):
            new_row.append(matrix[r][c])
        transposed.append(new_row)
    return transposed


matrix = [[1, 2, 3], [4, 5, 6]]
result = transpose(matrix)
print(result)  # Expected Output: [[1, 4], [2, 5], [3, 6]]
