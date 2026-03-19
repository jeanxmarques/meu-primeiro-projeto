preco_prod = float(input("Digite o valor original do produto: R$ "))

# Usando uma estrutura encadeada (do maior para o menor ou vice-versa)
if preco_prod > 200:
    porcentagem = 0.30
elif preco_prod > 150:
    porcentagem = 0.20
elif preco_prod >= 100:
    porcentagem = 0.10
else:
    porcentagem = 0.0

# Calculamos o desconto uma única vez no final
desc = preco_prod * porcentagem
valor_final = preco_prod - desc

print(f"\n--- Resumo da Compra ---")
print(f"Preço original: R$ {preco_prod:.2f}")
print(f"Desconto aplicado: {porcentagem*100:.0f}% (R$ {desc:.2f})")
print(f"Valor com desconto: R$ {valor_final:.2f}")