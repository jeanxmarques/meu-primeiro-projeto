import math

nome = input ("Digite o nome do corretor: ")
imovel = int (input("Digite quantidade de imóvel vendidos: "))
valor = float (input("Digite o valor total das vendas (R$): "))

salario = 1500 + (200 * imovel) + (valor * 0.05)

print (f"O salário final do {nome} é R$ {salario:.2f}")
