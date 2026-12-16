hours = int(input("Enter hours parked: "))
minutes = int(input("Enter minutes parked: "))
total_hours = hours + (minutes / 60)
if total_hours <= 0:
    fee = 0.0
elif total_hours <= 1:
    fee = total_hours * 2.0
elif total_hours <= 2:
    fee = 2.0 + (total_hours - 1) * 1.5
else:
    fee = 2.0 + 1.5 + (total_hours - 2) * 1.0

print(f"Total to pay: €{fee:.2f}")
