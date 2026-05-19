lista1 = []
lista2 = []
lista_total = []

for i in range (0,5):
    n1 = float (input(f"Digite o {i+1} da lista 1: "))
    n2 = float (input(f"Digite o {i+1} da lista 2: "))
    lista1.append(n1)
    lista2.append(n2)
    lista_total.append(n1)
    lista_total.append(n2)

print (f"Os valores da lista 1 são {lista1}")
print (f"Os valores da lsita 2 são {lista2}")
print (f"As 2 lista intercaladas fica {lista_total}")