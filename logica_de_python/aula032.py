"""
Faça um program que peça ao usuário para digitar um número inteiro,
informe se este número é par ou impar. caso o usuário não digite um número
inteiro, informe que não é um número inteiro 
"""

try:
    num = input("Digite um numero inteiro: ")
    num_int = int(num)

    if num_int % 2 == 0:
        print("Seu número é par")
    else:
        print("Seu número é impar")

except:
    print("Não é um número inteiro")

"""
Faça um programa que pergunte a hora ao usuário  e, baseando-se no horário
descrito, exiba a saudação apropriada. Ex.
Bom dia! 0-11, Boa tarde! 12-17 e Boa noite! 18-23
"""

hora = input("Informe a hora: ")

hora_num = int(hora)
if 0 <= hora_num <= 11:
    print("Bom dia!")

elif hora_num <= 17:
    print("Boa tarde!")

elif hora_num <= 23:
    print("Boa noite!")

else:
    print("Hora incorreta")

"""
Faça um programa que peça o primeiro nome do usuário. se o nome tiver 4 letras ou 
menos escreva 'Seu nome é curto'; se tiver entre 5 e 6 letras, escreva
'Seu nome é normal'; maior que 6 escreva  'Seu nome é muito grande'.
"""
nome = input("Infome o seu nome: ")
if len(nome) <= 4:
    print("Seu nome é curto")

elif len(nome) <= 6:
    print("Seu nome é normal")

else:
    print("Seu nome é muito grande")