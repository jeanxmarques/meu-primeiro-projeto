quant_peixes = float (input("Digite o peso em (Kg) pescado: "))

if quant_peixes > 50:
    excesso = quant_peixes - 50
    multa = excesso * 4
    print (f"Você pescou {quant_peixes:.2f} Kg de peixes.")
    print (f"Excedeu {excesso:.2f} Kg de peixes.")
    print (f"O valor da multa é de R$ {multa:.2f}!")
else:
    print (f"Quantidade em kg de peixe pescado dentro da lei!")