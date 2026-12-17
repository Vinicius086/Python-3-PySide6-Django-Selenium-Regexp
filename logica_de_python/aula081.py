# Introdução à função lambda (função anônima de uma linha)
# A função lambda é uma função como qualquer
# outra em Python. Porém, são funções anônimas
# que contém apenas uma linha. Ou seja, tudo
# deve ser contido dentro de uma única
# expressão.
# lista = [
#     {'nome': 'Luiz', 'sobrenome': 'miranda'},
#     {'nome': 'Maria', 'sobrenome': 'Oliveira'},
#     {'nome': 'Daniel', 'sobrenome': 'Silva'},
#     {'nome': 'Eduardo', 'sobrenome': 'Moreira'},
#     {'nome': 'Aline', 'sobrenome': 'Souza'},
# ]

# lista = [4, 32, 1, 34, 5, 6, 6, 21,]
# lista.sort(reverse=True)
# print(lista)

lista = [
    {'nome': 'Luiz', 'sobrenome': 'miranda'},
    {'nome': 'Maria', 'sobrenome': 'Oliveira'},
    {'nome': 'Daniel', 'sobrenome': 'Silva'},
    {'nome': 'Eduardo', 'sobrenome': 'Moreira'},
    {'nome': 'Aline', 'sobrenome': 'Souza'},
]

"""
def ordena(item):
    return item["nome"] # seleciona qual chave para ultilizar na função para ordena


lista.sort(key=ordena)
"""
# lista.sort(key=lambda item: item["nome"]) # a mesma função aterior só que em uma linha - ela só exibe o filtro
def exibir(lista):
    for item in lista:
        print(item)
    
    print()


l1 = sorted(lista, key=lambda item: item["nome"]) # esse permite cria uma nova variavel - só que é uma copia superficial caso queira compiar ultilize a biblioteca copy
l2 = sorted(lista, key=lambda item: item["sobrenome"])

exibir(l1)
exibir(l2)