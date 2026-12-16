P= float(input("Qual é o investimento inicial: "))
n= int(input("Quantas vezes a percentagem mexe num ano?"))
r= float(input("Qual é a percentagem que é ganha"))
t= int(input("Quantos anos deseja analisar?"))

A= P*(1+(r/n))^n*t

print(A)