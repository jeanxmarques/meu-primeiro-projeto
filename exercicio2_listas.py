lista = []

for i in range (0,5):
    n = float (input (f"\nDigite o {i+1}º número da lista: "))
    lista.append(n)  

print ("\n")
print (lista)
lista[1]=200
print ("\n")
print (lista)
lista.append(600)
print ("\n")
print (lista)
lista.insert(2,300)
print ("\n")
print (lista)
lista.remove(600)
print ("\n")
print (lista)
lista.pop(0)
print ("\n")
print (lista)
