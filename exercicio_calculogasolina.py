combustivel = input ("Qual combustivel vai abastecer? (A)Alcool ou (G)Gasolina: ").lower()
litros = float (input("Quantos litros vai abastecer: "))

if combustivel not in "ag":
    print ("Combustivel inexistente!")

if combustivel == "a" and litros <= 20:
    valor = 4.98 * litros * 0.98
elif combustivel == "a" and litros >20:
    valor = 4.98 * litros * 0.95
elif combustivel == "g" and litros <= 20:
    valor = 5.57 * litros * 0.96
elif combustivel == "g" and litros > 20:
    valor = 5.57 * litros * 0.94

if combustivel in "ag":
    print (f"O valor total do abastecimento é R$ {valor:.2f}")