x = int (input ("Digite a quantidade de cópias: "))

if x == 1:
    custo = 24.95 * (65/100) + 3
else:
    custo = (24.95 * x * (65/100)) + 3 + (0.75 * (x-1))
    
print (f"O Custo total da compra é: {custo:.2f}")
