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

pessoa = {
    "nome": "Vinicius Oliveira", 
    "sobrenome": "Barbosa",
    "idade": 900

}

pessoa.setdefault("idade", 0) # caso não tenha a chave idade ele retorna None ou o valor que a jente colocar mais caso tenha ele não autera
print(pessoa["idade"])
# print(pessoa.__len__()) # ele ler as chaves do dicionario
# print(len(pessoa)) # ele ler as chaves do dicionario
# print(list(pessoa.keys())) # Restorna uma lista feita com as chaves
# print(list(pessoa.values())) # Restorna uma lista feita com os valores da chave
# print(list(pessoa.items())) # Retorna uma lista com chave e o valor numa tupla


"""
for chave in pessoa:
    print(chave)
    
"""
"""
for valor in pessoa.values(): # faz o for só com os valores do dicionario
    print(valor)
"""
"""
for chave, valor in pessoa.items():
    print(chave, valor)
"""

