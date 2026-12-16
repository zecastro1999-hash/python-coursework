def find_two_largest(lst):
    if len(lst) < 2:
        return lst[:]

    if lst[0] >= lst[1]:
        first, second = lst[0], lst[1]
    else:
        first, second = lst[1], lst[0]

    for i in range(2, len(lst)):
        num = lst[i]
        if num >= first:
            second = first
            first = num
        elif num > second:
            second = num

    return [first, second]


numbers = [12, 35, 1, 10, 34, 1]
print(find_two_largest(numbers))  # Output: [35, 34]
