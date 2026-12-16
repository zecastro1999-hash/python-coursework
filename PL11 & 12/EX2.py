def linear_search_count(lst, target):
    count = 0
    for item in lst:
        if item == target:
            count += 1
    return count


numbers = [3, 5, 2, 3, 8, 3, 10]
print(linear_search_count(numbers, 3))  # Output: 3
