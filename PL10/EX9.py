maquinas = []

while True:
    nome = input("Digite o nome da máquina (ou 'fim' para terminar): ")

    if nome.lower() == "fim":
        break

    if nome != "":
        maquinas.append(nome)

n = len(maquinas)
for i in range(n):
    for j in range(0, n - i - 1):
        if maquinas[j].lower() > maquinas[j + 1].lower():
            maquinas[j], maquinas[j + 1] = maquinas[j + 1], maquinas[j]

print("\nTotal de máquinas para manutenção:", len(maquinas))
print("Lista ordenada alfabeticamente:", maquinas)


