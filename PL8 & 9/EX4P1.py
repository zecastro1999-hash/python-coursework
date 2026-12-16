import math

leg_a = float(input("escreva o tamanho da distância A: "))
leg_b = float(input("escreve o tamanho da distância B: "))

hypotenuse = math.sqrt(leg_a**2 + leg_b**2)

angle_radians = math.atan(leg_b / leg_a)
angle_degrees = math.degrees(angle_radians)

print(f"\nhipotenusa (C): {hypotenuse:.2f}")
print(f"Angulo entre o lado A e a hipotenusa: {angle_degrees:.2f}°")
