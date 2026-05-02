quantidade=0

for i in range (1,6):
    numero = int (input(f"Digite o {i}º numero inteiro positivo: "))
    div = numero % 2
    if div == 0:
        quantidade += 1

print (f"Você digitou {quantidade} números pares!")