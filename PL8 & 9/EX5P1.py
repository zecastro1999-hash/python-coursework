litros = float(input("qual a quantidade de litros: "))
if litros > 40:
    custo = (litros*1,4)*0,9
else :
    custo = (litros*1,4)
print("O custo do combustível é de ", custo, " euros.")