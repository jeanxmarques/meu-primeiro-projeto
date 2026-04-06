hora = float (input("Digite o valor da hora de trabalho: "))
tempo = float (input("Digite a quantidade de horas trabalhada: "))

salario_bruto = hora * tempo

ir = salario_bruto * 0.11
inss = salario_bruto * 0.08
sindicato = salario_bruto * 0.05

salario_liquido = salario_bruto - ir - inss - sindicato

print (f"Salário bruto é R$ {salario_bruto:.2f}")
print (f"Valor pago de INSS é de R$ {inss:.2f}")
print (f"Valor paga ao sindicato é de R$ {sindicato:.2f}")
print (f"O salário liquido é de R$ {salario_liquido:.2f}")