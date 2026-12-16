def sort_by_length(words):
    n = len(words)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if len(words[j]) < len(words[min_idx]):
                min_idx = j
        words[i], words[min_idx] = words[min_idx], words[i]


words = ["apple", "pie", "banana", "kiwi"]
sort_by_length(words)
print(words)  # Output: ['pie', 'kiwi', 'apple', 'banana']
