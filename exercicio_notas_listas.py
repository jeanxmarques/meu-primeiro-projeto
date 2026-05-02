aluno1=[]
aluno2=[]
aluno3=[]

for i in range (1,4):
    nota = int (input (f"\nDigite a {i}ª nota do primeiro aluno: "))
    aluno1.append(nota)
for i in range (1,4):
    nota = int (input (f"\nDigite a {i}ª nota do segundo aluno: "))
    aluno2.append(nota)
for i in range (1,4):
    nota = int (input (f"\nigite a {i}ª nota do terceiro aluno: "))
    aluno3.append(nota)

aluno1.sort()
aluno2.sort()
aluno3.sort()

total = aluno1 + aluno2 + aluno3

total.sort()

media1 = sum(aluno1) / 3
media2 = sum(aluno2) / 3
media3 = sum(aluno3) / 3   

media_geral = (media1+media2+media3) / 3

menor = min(total)
maior = max(total)

print (f"\nAs notas do primeiro aluno são: {aluno1}")
print (f"As notas do segundo aluno são: {aluno2}")
print (f"As notas do terceiro aluno são: {aluno3}")
print (f"A média do primeiro aluno é {media1:.2f}")
print (f"A média do segundo aluno é {media2:.2f}")
print (f"A média do terceiro aluno é {media3:.2f}")
print (f"A média geral é {media_geral:.2f}")
print (f"A menor nota entre os 3 aluno é {menor:.2f}")
print (f"A maior nota entre os 3 alunos é {maior:.2f}")