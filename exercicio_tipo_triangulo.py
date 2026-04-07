lado1 = float (input("Digite o lado 1 do triângulo: "))
lado2 = float (input("Digite o lado 2 do triângulo: "))
lado3 = float (input("Digite o lado 3 do triângulo: "))

if lado1 == 0 or lado2 == 0 or lado3 == 0 :
    print (f"Não forma um triângulo!")

if lado1 == lado2 == lado3:
    print (f"O triângulo é equilatero!")

if (lado1 == lado2 and lado3 != lado1) or (lado2 == lado3 and lado3 != lado1):
    print (f"O triângulo é isosceles!")

if lado1 != lado2 != lado3 != 0:
    print (f"O triângulo é escaleno!")