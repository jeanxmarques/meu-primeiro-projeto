vendas_regiao = {"Norte":15000,"Sul":22000,"Leste":18000,"Oeste":25000}
valores = []

for i in vendas_regiao.values():
    valores.append(i)

    print (valores)

    faturamento = sum(valores)
    fatmedio = faturamento / len(valores)

    print (f"\nO faturamento total é de {faturamento}")
    print (f"O faturamento médio é de {fatmedio}")