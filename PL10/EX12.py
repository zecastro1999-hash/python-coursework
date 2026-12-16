n = int(input("Digite o número de fornecedores: "))

fornecedores = []
for i in range(n):
    nome = input(f"Nome do fornecedor {i + 1}: ").strip()
    dias = int(input(f"Tempo de entrega de {nome} (em dias): "))
    fornecedores.append((nome, dias))

if n > 0:
    soma_dias = 0
    melhor_fornecedor = fornecedores[0][0]
    menor_tempo = fornecedores[0][1]

    for nome, dias in fornecedores:
        soma_dias += dias
        if dias < menor_tempo:
            menor_tempo = dias
            melhor_fornecedor = nome

    media = soma_dias / n

    abaixo_media = []
    for nome, dias in fornecedores:
        if dias < media:
            abaixo_media.append(nome)

    print(f"\nTempo médio de entrega: {media:.2f} dias")
    print(f"Fornecedor mais rápido: {melhor_fornecedor} ({menor_tempo} dias)")
    print(f"Fornecedores com entrega abaixo da média: {abaixo_media}")
else:
    print("Nenhum fornecedor introduzido.")
