notas = []
media = []
aluno = 0

for itot in range (1,11):
    notas_temp = []
    for i in range (1,5):
        nota = float (input (f"\nDigite a {i}ª nota do {itot} aluno: "))
        notas_temp.append(nota)
    notas.append(notas_temp)
    media_temp = sum(notas_temp)/4
    media.append(media_temp)
    if media_temp >= 7 :
        aluno += 1

print ("\n")

for i in range (len(notas)):
    print(f"Notas aluno {i+1}: {notas[i]}")

print ("\n")

for i in range (len(media)):
    print(f"Média aluno {i+1}: {media[i]}")

print ("\n")

print (f"Ao todo {aluno} estão com média maior ou igual 7.")