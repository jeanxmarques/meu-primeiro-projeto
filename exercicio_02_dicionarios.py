funcionarios = {1:"João", 2:"Pedro", 3:"Paulo", 4: "José"}

for i in funcionarios.keys():

    print ("\n",i , " - ", funcionarios[i])

chave = int (input ("\n Digite qual numero do funcionário deseja demitir: "))

del funcionarios[chave]

for i in funcionarios.keys():

    print ("\n",i , " - ", funcionarios[i])

print (f"\nFuncionário {chave} demitido com sucesso!")