numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def reverse_list(lst):
    for i in range(0, (len(lst))//2):
        temp= lst[i]
        lst[i] = lst[len(lst) - i - 1]
        lst[len(lst) - i - 1] = temp
    return lst
reverse_list(numbers)
print(numbers)
