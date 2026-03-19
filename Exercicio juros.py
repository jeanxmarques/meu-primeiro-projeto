PV = float (input ("Insira o valor do investimento :"))
n = int (input ("Quantos mesês deseja deixar aplicado o dinheiro?: "))
i = float (input ("Digite o valor da rentabilidade: "))

FV = PV * ((1+i/100)**n)

print (f"O valor do montante total é: {FV: 0.2f} ")
