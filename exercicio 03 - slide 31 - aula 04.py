#3) Elabore um programa que solicite uma frase ao usuário
#e escreva a frase toda em maiúscula. No mesmo programa
# a frase sem espaços em branco. Dica use replace.



frase = input ("Digite uma frase: ")
frase_minus = frase.upper()
resultado = frase_minus.replace(" ","")
print (resultado)
