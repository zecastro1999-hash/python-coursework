import math
tamanho = 1
ungraded = 0
total = 0
contador = 0
maior = 0
menor = 0
while tamanho != 0:
    tamanho = float(input("Digite o diâmetro da laranja em cm: "))
    v = float(4/3* math.pi * tamanho^3)
    if v > maior:
        maior = v
    if v < menor:
        menor = v
    if v <= 120:
        print("not classified")
        ungraded += 1
        contador += 1
    if v <= 250:
        print("class 1")
        total += v
        contador +=1
    if 250 < v <= 550:
        print("class 2")
        total += v
        contador +=1
    if 550 < v :
        print("not classified")
        ungraded += 1
        contador += 1
print("percentage os ungraded oranges: ", (ungraded / contador) * 100 )
print("percentage os ungraded oranges: ", ( total/ contador) * 100 )

