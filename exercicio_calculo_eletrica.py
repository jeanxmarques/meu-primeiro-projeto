op = 0

while op != 4:
    print (50 * "*")
    print (10 * " ","CALCÚLO DE GRANDEZAS ELÉTRICAS")
    print (50 * "*")
    print ("1. Tensão (em Volts)")
    print ("2. Resistência (em Ohms)")
    print ("3. Corrente (em Ampére)")
    print ("4. Sair")
    print (50 * "*")

    op = int (input("\nQual opção você deseja? "))

    if op == 1:
        resistencia = float (input("\nDigite o valor da resistência(Ohms): "))
        corrente = float (input("Digite o valor da corrente(A): "))
        tensao = resistencia * corrente
        print (f"\nO valor da tensão é {tensao:.2f} V")
    elif op == 2:
        tensao = float (input("\nDigite o valor da tensão(V): "))
        corrente = float (input("Digite o valor da corrente(A): "))
        resistencia = tensao / corrente
        print (f"\nO valor da resistência é {resistencia:.2f} Ohms")
    elif op == 3:
        tensao = float (input("\nDigite o valor da tensão(V): "))
        resistencia = float (input("Digite o valor da resistência(Ohms): "))
        corrente = tensao / resistencia
        print (f"\nO valor da corrente é {corrente:.2f} A")
    elif op == 4:
        print("Obrigado pela preferência!")
    else:
        print ("\nOpção inválida! Escolha 1, 2, 3 ou 4")