maquinas = []

while True:
    nome = input("Digite o nome da máquina (ou Enter vazio para terminar): ").strip()
    if nome == "":
        break
    maquinas.append(nome)

pares = []
for i in range(len(maquinas)):
    for j in range(len(maquinas)):
        if i != j:
            pares.append((maquinas[i], maquinas[j]))

print(f"Total de pares possíveis ({len(pares)}):", pares)
