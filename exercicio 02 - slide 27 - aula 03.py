var_deslocamento = float (input ("Digite a variação do deslocamento do objeto (m): "))
var_tempo = float (input ("Digite a variação do tempo percorrido(s): "))

if var_tempo == 0:
    print ("Erro de calculo: tempo não pode ser igual a zero!")

else:
    velo_media = var_deslocamento / var_tempo
    print (f"Distância em metros do objeto: {var_deslocamento:.2f}")
    print (f"Tempo em segundos percorrido do obejto: {var_tempo:.2f}")
    print (f"Velocidade média calculada: {velo_media:.2f}")
