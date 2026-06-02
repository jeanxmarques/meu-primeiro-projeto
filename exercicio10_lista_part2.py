precos = {"celular": 1500, "tablet": 2500, "notebook": 5000}
print (precos)
aumento = float (input("\nDigite o percentual desejado: "))
for i in precos.keys():
    precos[i] = precos[i]*(1+(aumento/100))
    #precos.update (i:(precos[i]*(1+(aumento/100))))
print (precos)