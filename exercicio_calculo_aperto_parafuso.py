torqueapl = float (input ("Insira o valor do torque aplicado em (Nm): "))
torquerec = float (input ("Insira o valor do torque recomendado para peça em (Nm): "))

diferenca = abs (torqueapl - torquerec)
porcentagem = (diferenca*100)/torquerec

if porcentagem <= 10 :
    print ("O parafuso esta apertado corretamente.")
else :
    print ("O parafuso não esta apertado corretamente!")