def longest_increasing_subsequence(numbers):
    n = len(numbers)
    if n == 0:
        return "0, Longest subsequence is: "

    dp = [1] * n
    prev = [-1] * n

    for i in range(1, n):
        for j in range(i):
            if numbers[j] < numbers[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j

    best_len = dp[0]
    best_end = 0
    for i in range(1, n):
        if dp[i] > best_len:
            best_len = dp[i]
            best_end = i

    subseq = []
    idx = best_end
    while idx != -1:
        subseq.append(numbers[idx])
        idx = prev[idx]
    subseq.reverse()

    seq_str = ", ".join(str(x) for x in subseq)
    return f"{best_len}, Longest subsequence is: {seq_str}"


numbers = [99, 10, 30, 9, 33, 50, 41, 15, 17, 60, 18, 19, 23]
print(longest_increasing_subsequence(numbers))
# Output: 6, Longest subsequence is: 10, 15, 17, 18, 19, 23
