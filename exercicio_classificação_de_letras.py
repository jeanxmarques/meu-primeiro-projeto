letra = input ("Digite um letra: ").strip().lower()

if len(letra) != 1 or not letra.isalpha():
    print("Erro: Por favor, digite apenas uma única LETRA do alfabeto!")

elif letra in "aeiou" :
    print ("A letra digitada é uma vogal!")

elif letra in "kwy" :
    print ("A letra digitada é um estrangerismo!")

else :
    print ("A letra digitada é uma consoante!")

