numeros = [10, 21, 4, 45, 66, 93, 11]
par = 0
impar = 0
div = 0

for i in range (len(numeros)):
    div = numeros[i] % 2
    if div == 0:
        par += 1
    else:
        impar += 1

print (f"A lista possui {par} números pares e {impar} números ímpares")
