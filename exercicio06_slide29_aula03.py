dinheiro = float (input("Qual a quantidade de dinheiro pretende usar na viagem: "))
litros = dinheiro / 4.95
km = litros * 20
print (f"Valor disponível: R$ {dinheiro:.2f}")
print (f"Quantidade de litros que da para comprar: {litros:.2f} L")
print (f"Quantidade de quilometros que da pra rodar: {km:.2f} Km")