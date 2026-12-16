def sort_by_score(students):
    result = students[:]
    n = len(result)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if result[j][1] > result[max_idx][1]:
                max_idx = j
        result[i], result[max_idx] = result[max_idx], result[i]
    return result


students = [("Alice", 85), ("Bob", 90), ("Charlie", 78)]
print(sort_by_score(students))
# Output: [('Bob', 90), ('Alice', 85), ('Charlie', 78)]
