import math

rmaior = float (input ("Digite o valor do raio maior: "))
rmenor = float (input("Digite o valor do raio menor: "))

area = math.pi * (rmaior**2 - rmenor**2)

print (f"A área da coroa circular é: {area:.2f}")