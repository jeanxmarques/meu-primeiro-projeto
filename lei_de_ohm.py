v = float (input("Digite o valor da tensão (Volts): "))
i = float (input("Digite o valor da corrente (Amperes): "))
r = float (input("Digite o valor da resistência (Ohms): "))

vreal = i * r

if vreal == v :
    print ("O componente obedece a lei de ohm!")
else:
    print ("O componente não obedece a lei de ohm!")
