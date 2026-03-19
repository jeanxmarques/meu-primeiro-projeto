peso = float (input("Digite valor do peso (Kg): "))
altura = float (input("Digite o valor da altura (m): "))

imc = peso / altura**2

if imc >= 40:
    resultado = "com obesidade grave/mórbida (classe 3)"
elif imc >= 35:
    resultado = "com obesidade moderada (classe 2)"
elif imc >= 30:
    resultado = "com obesidade leve (classe 1)"
elif imc >= 25:
    resultado = "com sobrepeso"
elif imc >= 18.5:
    resultado = "com peso normal"
else:
    resultado = "abaixo do peso"

print (f"Seu IMC é {imc:.2f} você esta {resultado}!")