valor = float (input("Digite um valor: "))
maior = valor
menor = valor
soma=0
i=0

while valor != -1:
    i+=1
    soma = soma + valor
    if valor > maior and valor != -1:
        maior = valor
    if valor < menor and valor != -1:
        menor = valor
    valor = float (input("Digite um valor: "))

if i>0:
    
    media = soma / i

    print(f"A soma de todos números inseridos é {soma:.2f}.")
    print(f"A média de todos números inseridos é {media:.2f}.")
    print(f"O maior número inserido é {maior:.2f}.")
    print(f"o menor número inserido é {menor:.2f}.")

else:
    print(f"Não foi digitado nenhum número válido para somatória!")
