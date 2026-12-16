n = int(input("Enter a positive integer: "))

if n <= 1:
    print(f"{n} is not a perfect number.")
else:
    divisors_sum = 0
    for i in range(1, (n // 2) + 1):
        if n % i == 0:
            divisors_sum += i

    if divisors_sum == n:
        print(f"{n} is a perfect number.")
    else:
        print(f"{n} is not a perfect number.")
