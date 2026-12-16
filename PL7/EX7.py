from os import dup2

num = float(input("Digite um valor: "))
if num<100 or num>999:
    print("Number does not have 3 digits")
else:
    d3 = int(num % 10)
    d2 = int(num/10)%10
    d1 = int(int(num/10)/10)%10
    print(d1,"",d2,"",d3)