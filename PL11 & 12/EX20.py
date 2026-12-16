def diagonal_sums(matrix):
    diag_num = 1
    total_rows = len(matrix)

    for start_row in range(total_rows):
        r = start_row
        c = 0
        count = 0
        diag_sum = 0

        while r < total_rows and c < len(matrix[r]):
            diag_sum += matrix[r][c]
            count += 1
            r += 1
            c += 1

        if count >= 2:
            print(f"Diagonal {diag_num}: {diag_sum}")
            diag_num += 1


matrix = [
    [1],
    [2, 3],
    [4, 5, 6],
    [7, 8, 9, 10],
    [11, 12, 13],
    [14, 15],
    [16],
]

diagonal_sums(matrix)
