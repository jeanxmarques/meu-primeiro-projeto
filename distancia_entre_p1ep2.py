import math

x1 = float (input ("Digite o valor de X1 do ponto P1: "))
y1 = float (input ("Digite o valor de Y1 do ponto P1: "))
x2 = float (input ("Digite o valor de X2 do ponto P2: "))
y2 = float (input ("Digite o valor de Y2 do ponto P2: "))

d = math.sqrt(math.pow(x2-x1,2)+ math.pow(y2-y1,2))

print (f"Ponto P1 no plano cartesiano é ({x1:.2f},{y1:.2f})")
print (f"Ponto P2 no plano cartesiano é ({x2:.2f},{y2:.2f})")
print (f"A distância entre os 2 pontos é {d:.2f}")
