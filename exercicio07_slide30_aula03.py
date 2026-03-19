preco_prod = float (input ("Digite o valor original do produto: "))
desc = preco_prod * 0.2
valor_final = preco_prod - desc
print (f"Preço original do produto é R$ {preco_prod:.2f}")
print (f"Você ganhou R$ {desc:.2f} de desconto na compra!")
print (f"Valor do produto final com desconto é de R$ {valor_final:.2f}")