lado1 = float (input("Digite o lado 1 do triângulo: "))
lado2 = float (input("Digite o lado 2 do triângulo: "))
lado3 = float (input("Digite o lado 3 do triângulo: "))

if (lado1+lado2 > lado3) and (lado2+lado3 > lado1) and (lado1+lado3 > lado2) :
    if lado1 == lado2 == lado3:
        print (f"O triângulo é equilatero!")

    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Tipo: Isósceles!")
    
    else:
        print (f"O triângulo é escaleno!")
else:
    print (f"De acordo com os lados, não forma um triângulo!")