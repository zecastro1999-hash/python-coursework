def soma_lista(lista):
    soma = 0
    for i in range(0, len(lista)):
        soma = lista[i] + soma
    return soma

lst = []
n = int(input("quantas máquinas a sua fabrica tem: \n"))
for i in range(0,n):
    valor = int(input("Digite a quantidade produzida: \n"))
    lst.append(valor)
print("A soma da quantidade produzida é de:", soma_lista(lst))
