n1 = float (input ("Digite um valor: "))
n2 = float (input ("Digite outro valor: "))
try:
    print ("O valor da divisão é: ", n1 / n2)

except ZeroDivisionError:
    
    print ("Divisão por zero - inválida!")
