import math

dinterno = float (input("Digite o diâmetro interno (m): "))
velocidade = float (input("Digite a velocidade do fluido (m/s): "))

area = (math.pi * dinterno**2) / 4
vazao = area * velocidade

print (f"A vazão do fluido é de {vazao:.2f} m³/s")
