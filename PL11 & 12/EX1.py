def selection_sort(lst):
    n = len(lst)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_idx]:
                min_idx = j
        lst[i], lst[min_idx] = lst[min_idx], lst[i]


numbers = [29, 10, 14, 37, 13]
selection_sort(numbers)
print(numbers)  # Output: [10, 13, 14, 29, 37]
