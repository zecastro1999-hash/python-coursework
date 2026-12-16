def largest_zigzag_sequence(matrix):
    n = len(matrix)
    if n == 0:
        return 0, []
    if n == 1:
        return matrix[0][0], [matrix[0][0]]

    # dp[r][c] guarda a maior soma possivel do topo ate (r, c)
    # parent[r][c] guarda a coluna escolhida na linha anterior (r - 1)
    dp = []
    parent = []
    for r in range(n):
        dp.append([0] * n)
        parent.append([-1] * n)

    for c in range(n):
        dp[0][c] = matrix[0][c]

    for r in range(1, n):
        for c in range(n):
            best_prev_sum = None
            best_prev_col = -1
            for prev_c in range(n):
                if prev_c != c:
                    if best_prev_sum is None or dp[r - 1][prev_c] > best_prev_sum:
                        best_prev_sum = dp[r - 1][prev_c]
                        best_prev_col = prev_c
            dp[r][c] = matrix[r][c] + best_prev_sum
            parent[r][c] = best_prev_col

    best_total = dp[n - 1][0]
    best_last_col = 0
    for c in range(1, n):
        if dp[n - 1][c] > best_total:
            best_total = dp[n - 1][c]
            best_last_col = c

    seq = [0] * n
    curr_col = best_last_col
    for r in range(n - 1, -1, -1):
        seq[r] = matrix[r][curr_col]
        curr_col = parent[r][curr_col]

    return best_total, seq


matrix = [
    [3, 1, 2],
    [4, 8, 5],
    [6, 9, 7],
]

max_sum, sequence = largest_zigzag_sequence(matrix)
print(f"{max_sum}.")
print("Sequence is " + " -> ".join(str(x) for x in sequence) + ".")
