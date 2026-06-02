produto = {}

for i in range (0,3):
    nome = input (f"\nDigite o nome do {i+1}º produto: ")
    valor = float(input (f"Digite o valor do {i+1}º produto: "))
    produto.update({nome:valor})

print ("\nOs produtos cadastrados são: ")

for prod,preco in produto.items():
    print (f"{prod} = R$ {preco:.2f}")    