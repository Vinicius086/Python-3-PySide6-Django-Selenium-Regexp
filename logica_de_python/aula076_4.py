# Métodos úteis dos dicionários em Python
# len - quantas chaves
# keys - iterável com as chaves
# values - iterável com os valores
# items - iterável com chaves e valores
# setdefault - adiciona valor se a chave não existe
# copy - retorna uma cópia rasa (shallow copy)
# get - obtém uma chave
# pop - Apaga um item com a chave especificada (del)
# popitem - Apaga o último item adicionado
# update - Atualiza um dicionário com outro
import copy # para copia 100% um dicionario para um novo dicionario

d1 = {
    "c1": 1,
    "c2": 2,
    "l1": [0,1,2],

}

# d2 = d1 # nesse tipo de copia as variaveis compartilão o mesmo dicionario
# tipo se altera o d2 o d1 tambem é auterado assim como ocorre sendo ao contrario

"""
d2["c1"] = 1000 
print(d1)
"""
"""
d2 = d1.copy() # dessa forma cada variavel tem o seu dicionario separado
# só não consegue copiar lista multveis

d2["c1"] = 1000
d2["l1"][1] = 9999 # tanto o dicionario d1 como o d2 são alterados

print(d1)
print(d2)
"""

d2 = copy.deepcopy(d1)

d2["c1"] = 1000
d2["l1"][1] = 9999 # agora os dicionarios possue valores diferenates

print(d1)
print(d2)