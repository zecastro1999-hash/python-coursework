def count_even_odd(lst):
    even_count = 0
    odd_count = 0

    for num in lst:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    return even_count, odd_count
numbers = [1, 2, 3, 4, 5, 6, 7]
evens, odds = count_even_odd(numbers)
print(f"Even: {evens}, Odd: {odds}")
