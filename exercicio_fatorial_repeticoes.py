numero = int (input("Digite um número inteiro para fazer o fatorial: "))
fat = 1
resultado = ""

for i in range (numero,0,-1):
    fat = fat * i
    if i == 1:
        resultado = resultado + f" {i}"
    else:
        resultado=resultado + f" {i} ."

print (f"O fatorial de {numero} é {fat}.")
print (f"{numero}! = {resultado} = {fat}")