lista = []

for i in range (0,5):
    n = float (input (f"\nDigite o {i+1}º número da lista: "))
    lista.append(n)  

print ("\n")
print (lista)
print (f"O elemento 3 da lista é {lista[2]}")
print (f"O tamanho da lista é de {len(lista)} elementos!")

if len(lista) == 0:
    print("A lista esta vazia")
else:
    print("A lista NÃO esta vazia")
