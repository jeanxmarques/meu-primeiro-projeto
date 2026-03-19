x = (float (input ("Digite valor de X: ")))
y = (float (input ("Digite valor de Y: ")))

if x == y:
    print ("X e Y não pode ser iguais, resultará em divisão por Zero!")

else:
    z = (x**2+y**2)/ (x - y)
    print (f"Valor de Z: {z:.2f}")


