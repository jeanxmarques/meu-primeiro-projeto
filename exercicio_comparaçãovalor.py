valor = float (input ("Digite um valor qualquer: "))

if valor > 0 :
    resultado = "positivo"
elif valor == 0 :
    resultado = "igual a zero"
else :
    resultado = "negativo"

print (f"O {valor:.2f} é {resultado}!")
