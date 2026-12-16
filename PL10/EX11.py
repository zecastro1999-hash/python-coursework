n = int(input("Quantas linhas de produção existem? "))

quantidades = []
for i in range(n):
    qtd = int(input(f"Quantidade produzida na linha {i + 1}: "))
    quantidades.append(qtd)

if n > 0:
    soma = 0
    maior = quantidades[0]
    linha_maior = 1
    menor = quantidades[0]
    linha_menor = 1

    for i in range(n):
        val = quantidades[i]
        soma += val
        if val > maior:
            maior = val
            linha_maior = i + 1
        if val < menor:
            menor = val
            linha_menor = i + 1

    media = soma / n
    if media.is_integer():
        media = int(media)

    desvios = []
    desvios_fmt = []
    for val in quantidades:
        d = val - media
        if isinstance(d, float) and d.is_integer():
            d = int(d)
        desvios.append(d)
        if d > 0:
            desvios_fmt.append(f"+{d}")
        else:
            desvios_fmt.append(str(d))

    print(
        f"Average = {media}, Highest = {maior} (line {linha_maior}), "
        f"Lowest = {menor} (line {linha_menor}) and "
        f"Deviations = [{', '.join(desvios_fmt)}]"
    )
else:
    print("Nenhuma linha de produção registada.")
