def add_matrices(matrix1, matrix2):
    rows = len(matrix1)
    cols = len(matrix1[0]) if rows > 0 else 0
    result = []
    for r in range(rows):
        row_sum = []
        for c in range(cols):
            row_sum.append(matrix1[r][c] + matrix2[r][c])
        result.append(row_sum)
    return result


def read_matrix(rows, cols, name):
    mat = []
    print(f"Introduza os elementos da {name} ({rows}x{cols}):")
    for r in range(rows):
        row = []
        for c in range(cols):
            val = int(input(f"  [{r}][{c}]: "))
            row.append(val)
        mat.append(row)
    return mat


raw_rows = input("Número de linhas das matrizes (ou Enter para correr o exemplo de teste): ").strip()
if raw_rows == "":
    matrix1 = [[1, 2], [3, 4]]
    matrix2 = [[5, 6], [7, 8]]
else:
    r_count = int(raw_rows)
    c_count = int(input("Número de colunas das matrizes: "))
    matrix1 = read_matrix(r_count, c_count, "Matriz 1")
    matrix2 = read_matrix(r_count, c_count, "Matriz 2")

result = add_matrices(matrix1, matrix2)
print(result)  # Expected Output: [[6, 8], [10, 12]]
