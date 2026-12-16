
temp = float(input("Enter the temperature value: "))
current = input("Enter the current scale (C, F, K): ").strip().upper()
desired = input("Enter the desired scale (C, F, K): ").strip().upper()

if current == desired:
    result = temp
elif current == "C" and desired == "F":
    result = 32 + (9 * temp) / 5
elif current == "C" and desired == "K":
    result = temp + 273
elif current == "F" and desired == "C":
    result = (temp - 32) * 5 / 9
elif current == "F" and desired == "K":
    result = ((temp - 32) * 5 / 9) + 273
elif current == "K" and desired == "C":
    result = temp - 273
elif current == "K" and desired == "F":
    result = 32 + (9 * (temp - 273)) / 5
else:
    print("Invalid temperature scale entered.")
    return
print(f"{temp}°{current} is equal to {result:.2f}°{desired}")