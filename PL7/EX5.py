def CtF(temperatura):
    temperatura = (temperatura*1.8)+32
    return temperatura

def FtC(temperatura):
    temperatura = (temperatura-32)/1,8
    return temperatura

print("Converter de celcius para fahrenheit (1)")
print("Converter de fahrenheit para celcius (2)")
escolha=0
while escolha != 1 and escolha != 2:
    escolha = int(input("digite qual a opcão"))
if escolha == 1:
    temperatura = float(input("digite qual a temperatura"))
    temperatura = CtF(temperatura)
    print("temperatura convertida em Fahrenheit é", temperatura)
else:
    temperatura = float(input("digite qual a temperatura"))
    temperatura = FtC(temperatura)
    print("temperatura convertida em Celcius é", temperatura)