import math

b = float (input ("Digite o valor do cateto b: "))
c = float (input ("Digite o valor do cateto c: "))

a = math.hypot (b,c)

print (f"O valor da hipotenusa do triangulo retângulo é {a:.2f}.")
