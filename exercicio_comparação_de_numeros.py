n1 = float (input ("Digite o primeiro número: "))
n2 = float (input ("Digite o segundo número: "))

if n1 > n2 :
    print (f"O numero {n1:.2f} é maior que {n2:.2f}!")
elif n2 > n1:
    print (f"O numero {n2:.2f} é maior que {n1:.2f}!")
else :
    print ("Os números são iguais!")
