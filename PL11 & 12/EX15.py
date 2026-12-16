def multiply_matrices(matrix1, matrix2):
    if len(matrix1) == 0 or len(matrix2) == 0:
        return []
    rows1 = len(matrix1)
    cols1 = len(matrix1[0])
    rows2 = len(matrix2)
    cols2 = len(matrix2[0])

    if cols1 != rows2:
        print("Incompatible matrix dimensions for multiplication.")
        return None

    result = []
    for i in range(rows1):
        new_row = []
        for j in range(cols2):
            cell_sum = 0
            for k in range(cols1):
                cell_sum += matrix1[i][k] * matrix2[k][j]
            new_row.append(cell_sum)
        result.append(new_row)
    return result


matrix1 = [[1, 2], [3, 4]]
matrix2 = [[5, 6], [7, 8]]
result = multiply_matrices(matrix1, matrix2)
print(result)  # Expected Output: [[19, 22], [43, 50]]
