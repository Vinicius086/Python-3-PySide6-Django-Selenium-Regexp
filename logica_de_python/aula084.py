# Introdução à List comprehension em Python
# List comprehension é uma forma rápida para criar listas
# a partir de iteráveis.
# print(list(range(10)))

import pprint

def p(v):
    pprint.pprint(v, sort_dicts=False, width=40)


lista = []
for numero in range(10):
    lista.append(numero)

# print(lista)

# lista = [numero for numero in range(10)] # valor que esta na frente do for seria o valor que é para ser adicionado na lista

lista = [
    numero * 2 
         for numero in range(10)
] 
# print(list(range(10)))
# print(lista)
# Mapeamento de dados em list comprehension
produtos = [
    {'nome': 'p1', 'preco': 20, },
    {'nome': 'p2', 'preco': 10, },
    {'nome': 'p3', 'preco': 30, },
]

"""
novos_produtos = [
    produto
    for produto in produtos

]
"""
# dezempacotando um dicionaro em uma lista
"""
novos_produtos = [
    {**produto, "preco": produto["preco"] * 1.05} # dessa forma da para autera uos valores de acordo com a chave escolhida que aqui no caso foi o 'preco' feito um calculo para almentar uns 5% porcento
    for produto in produtos

]
"""
"""
novos_produtos = [
    {**produto, "preco": produto["preco"] * 1.05} 
    if produto["preco"] > 20 else {**produto} # inserindo um if no codigo da list comprehension para fazer o almento só em produtos aima de 20
    for produto in produtos

]
"""

# print(*novos_produtos, sep="\n")

# p(novos_produtos)

# os valores apos o for serva como um sistema de filtro
# lista = [n for n in range(10) if n < 5] 
# print(lista)

novos_produtos = [
    {**produto, "preco": produto["preco"] * 1.05} 
    if produto["preco"] > 20 else {**produto}
    for produto in produtos
    # if produtos["preco"] > 10 # esse filtro só esta calculando do valor antigo do dicionario não do valor apos o acrecio de 5% (1.05)
    if (produto["preco"] >= 20 and produto["preco"]*1.05) > 10 # calculo tem que ser feito dentro desse infem para ai sim ele considera ele 

]

p(novos_produtos)