def dianumero(dia):
    if dia == "Domingo":
        num = int(0)
        return num
    elif dia == "Segunda":
        num = int(1)
        return num
    elif dia == "Terca":
        num = int(2)
        return num
    elif dia == "Quarta":
        num = int(3)
        return num
    elif dia == "Quinta":
        num = int(4)
        return num
    elif dia == "Sexta":
        num = int(5)
        return num
    else:
        num = int(6)
        return num

def numerodia(dia):
    if dia == int(0):
        num = "Domingo"
        return num
    elif dia ==  int(1):
        num = "Segunda"
        return num
    elif dia == int(2):
        num = "Terça"
        return num
    elif dia == int(3):
        num = "Quarta"
        return num
    elif dia == int(4):
        num = "Quinta"
        return num
    elif dia == int(5):
        num = "Sexta"
        return num
    else:
        num = "Sábado"
        return num

Dia = str(input("Qual é o dia em que planeia começar \n"))
lengh = int(input("quantos dias pretende ficar\n"))

dia = dianumero(Dia)
final_dia = (dia + lengh) % 7
resultado = numerodia(final_dia)
print("Deve voltar na", resultado)