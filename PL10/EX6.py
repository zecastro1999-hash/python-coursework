numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def reverse_list(lst):
    for i in range(0, len(lst)):
        lst[i] = lst[i] * 2
    return lst
reverse_list(numbers)
print(numbers)
