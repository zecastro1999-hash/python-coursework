
largest_odd = None
largest_pos = 0
current_pos = 0
while True:
    num = int(input("Enter an integer (0 to stop): "))
    if num == 0:
        break
    current_pos += 1
    if num % 2 != 0:
        if largest_odd is None or num > largest_odd:
            largest_odd = num
            largest_pos = current_pos

if largest_odd is not None:
    print(f"Largest odd number: {largest_odd}")
    print(f"Position in sequence: {largest_pos}")
else:
    print("No odd numbers were entered.")
