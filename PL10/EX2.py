def  find_max(lst):
    maior = lst[0]
    for num in lst:
        if num < menor:
            menor = num
    return menor
def find_min(lst):
    maior = lst[0]
    for num in lst:
        if num > maior:
            maior = num
    return maior


