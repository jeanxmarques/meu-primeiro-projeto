n1 = float (input("Insira um número qualquer: "))
comp = float (input("Informe o comprimento da sala (m): "))
lar = float (input("Informe a largura da sala (m): "))
valor = float (input ("Informe o valor da compra (R$): "))
des = float (input ("Informe um valor em percentual de desconto (%): "))

dobro = n1 * 2

area = comp * lar

pago = valor * (1-(des /100))

print (f"O dobro de {n1:.2f} é {dobro:.2f}!")
print (f"A área da sala de comprimento {comp:.2f} e largura {lar:.2f}, é {area:.2f}")
print (f"O valor final a ser pago da compra de R$ {valor:.2f} com desconto de {des:.2f}%, é de R$ {pago:.2f}!")
