def has_path(matrix):
    if len(matrix) == 0 or len(matrix[0]) == 0:
        return False

    rows = len(matrix)
    cols = len(matrix[0])
    if matrix[0][0] == 0 or matrix[rows - 1][cols - 1] == 0:
        return False

    reachable = []
    for r in range(rows):
        reachable.append([False] * cols)

    reachable[0][0] = True
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == 1:
                if r > 0 and reachable[r - 1][c]:
                    reachable[r][c] = True
                if c > 0 and reachable[r][c - 1]:
                    reachable[r][c] = True

    return reachable[rows - 1][cols - 1]


matrix = [
    [1, 1, 0],
    [0, 1, 1],
    [0, 0, 1],
]

print(f"Path exists: {has_path(matrix)}")  # Output: Path exists: True
