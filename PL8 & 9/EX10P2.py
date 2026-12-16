number = int(input("Enter an integer: "))

temp = abs(number)
total = 0

while temp > 0:
    digit = temp % 10
    total += digit
    temp //= 10

print(f"Sum of the digits of {number}: {total}")
