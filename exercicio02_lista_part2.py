estoque = {"teclado":50,"mouse":120,"monitor":30}

prod = input ("Digite o nome do produto: ").lower().strip()

if prod in estoque:
    print (f"O {prod} possui {estoque[prod]}")
else:
    print ("Produto não encontrado no sistema!")