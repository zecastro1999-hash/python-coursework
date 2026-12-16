qnt = int(input("qual é a quantidade de unidades vendidas"))
profit = (qnt * 14.9)-(qnt * 8)
vat = qnt * 0.23
fee = vat + 0.10
print("O profit é de: ",profit," euros, o custo de VAT é de : ",vat," euros, já o custo total de impostos é de : ",fee," euros.")