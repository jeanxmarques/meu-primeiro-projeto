gen = input ("Digite o seu sexo,(F) feminino ou (M) masculino: ")

if gen == "f" or gen == "F" :
    print (f"Você é do sexo feminino!")
    
if gen == "m" or gen == "M" :
    print (f"Você é do sexo masculino!")
    
       
if gen != "m" and gen != "M" and gen != "f" and gen != "F" :
    print ("Sexo inválido!")
