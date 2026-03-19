FV = float (input ("Insira o valor final que deseja do investimento :"))
n = int (input ("Quantos mesês deseja deixar aplicado o dinheiro?: "))
i = float (input ("Digite o valor da rentabilidade: "))

PV = FV / ((1+i/100)**n)

print (f"O valor do inicial necessário é: {PV: 0.2f} ")
