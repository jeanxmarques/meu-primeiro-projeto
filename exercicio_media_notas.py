n1 = float (input ("Digite a primeira nota: "))
n2 = float (input ("Digite a segunda nota: "))
n3 = float (input ("Digite a terceira nota: "))

media = (n1+n2+n3) / 3

print (f"A média das notas é {media:.2f}!")

if media >= 7 :
    resultado = "Parabéns! Sua média é alta."
elif media >= 5 :
    resultado = "Sua média é razoável."
else :
    resultado = "Sua média é baixa. É uma boa oportunidade para melhorar."

print (resultado)
