velp = int (input ("Digite a velocidade máxima permitida (Km/h): "))
velm = int (input ("Digite a velocidade do motorista (Km/h): "))

velcal = velm - velp

if velcal <= 0 :
    print ("Velocidade normal, você esta dentro da lei!")

if velcal >= 31 :
    multa = 574.62
    ponto = 7
    cond = "Gravissima"
elif velcal >= 11 :
    multa = 127.69
    ponto = 5
    cond = "Média"
elif velcal > 0 :
    multa = 85.13
    ponto = 3
    cond = "Leve"

if velcal > 0:
    print (f"Você ultrapassou o limíte da velocidade, o valor da multa é de R$ {multa:.2f} e vai levar {ponto} pontos na carteira por ser uma multa {cond}!")
