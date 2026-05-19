lista1 = []
lista2 = []
lista3 = []

for i in range (0,3):
    n1 = float (input(f"Digite o {i+1}º valor da lista 1: "))
    lista1.append(n1)

for i in range (0,3):
    n2 = float (input(f"Digite o {i+1}º valor da lista 2: "))
    lista2.append(n2)

for i in range (0,3):
    soma = lista1[i] + lista2[i]
    lista3.append(soma)

print ("\n",lista1)
print ("\n",lista2)
print ("\n",lista3)