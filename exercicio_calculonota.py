n1 = float (input("Digite a primeira nota: "))
n2 = float (input("Digite a segunda nota: "))

media = (n1+n2)/2

if media == 10 :
    resultado = "aprovado com distinção"
elif media >= 7 :
    resultado = "aprovado!"
elif media < 7 :
    resultado = "reprovado"


print (f"Sua média é {media:.2f} e você esta {resultado}")
