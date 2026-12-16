def find_median(numbers):
    sorted_nums = numbers[:]
    n = len(sorted_nums)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if sorted_nums[j] < sorted_nums[min_idx]:
                min_idx = j
        sorted_nums[i], sorted_nums[min_idx] = sorted_nums[min_idx], sorted_nums[i]

    mid = n // 2
    if n % 2 == 1:
        return sorted_nums[mid]
    return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2


numbers = [3, 1, 4, 2]
print(find_median(numbers))  # Output: 2.5
