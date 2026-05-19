lista = []
x = int (input("Digite o valor de X: "))
y = int (input("Digite o valor de y: "))

if x >= y:
    print ("\nX não pode ser maior que Y!")
else:
    while x <= y:
        lista.append(x)
        x += 1
    print ("\n", lista)