# Operadores in e not in
# Strings são iteráveis
#  0 1 2 3 4 5 6 7
#  V i n i c i u s
# -8-7-6-5-4-3-2-1

# nome = 'Vinicius'

# print(nome[2]) # Busca a letra da string pela indice começadp do 0
# rint(nome[-6]) # contagem da string com numero negativo começa com 1 pelo final

# print("n" in nome)
# print("a" in nome)
# print(10*"-")
# print("ini" not in nome)
# print("cal" not in nome)

nome = input("Digite seu nome: ")
encontra = input("Digite o que deseja encontra: ")

if encontra in nome:
    print(f"{encontra} está em {nome}")

else:
    print(f"{encontra} não esta em {nome}")