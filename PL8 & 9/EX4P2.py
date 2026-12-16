import math
tamanho = 1
while tamanho != 0:
    tamanho = float(input("Digite o diametro da laranja em cm: "))
    v = float(4/3* math.pi * tamanho^3)
    if v <= 120:
        print("not classified")
    if 120 < v <= 250:
        print("class 1")
    if 250 < v <= 550:
        print("class 2")
    if 550 < v :
        print("not classified")
