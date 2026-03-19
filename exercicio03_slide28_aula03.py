import math

# Entrada de dados
raio = float(input("Digite o raio do círculo: "))

# Cálculos
perimetro = 2 * math.pi * raio
area = math.pi * (raio**2)

# Exibição dos resultados com formatação
print(f"Raio: {raio:.2f}")
print(f"Perímetro: {perimetro:.2f}")
print(f"Área: {area:.2f}")