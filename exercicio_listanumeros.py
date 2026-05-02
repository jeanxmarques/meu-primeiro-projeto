lista = []

for i in range (1,11):
    n = float (input(f"Digite o {i} numero da lista: "))
    lista.append(n)

print (lista[::-1])
