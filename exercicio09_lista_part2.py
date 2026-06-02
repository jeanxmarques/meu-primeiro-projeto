metas = {"jan": 1000, "fev": 1200, "mar": 1100} 
gastos = {"jan": 900, "fev": 1350, "mar": 1100}
for i in gastos.keys():
    if gastos[i] <= metas[i]:
        print (f"Mês {i}: Dentro do orçamento.")
    if gastos[i] > metas[i]:
        diferenca = gastos[i] - metas[i]
        print (f"Mês {i}: Orçamento estourado em R${diferenca}")