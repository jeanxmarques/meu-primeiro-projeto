vendas = [2000, 5000, 1000, 8000, 3000]
soma = 0
for i  in vendas:
    if i > 4000:
        soma = soma + (i*0.1)
    else:
        soma = soma + (i*0.05)
print(f"O valor total da comissão é: {soma:.2f}")