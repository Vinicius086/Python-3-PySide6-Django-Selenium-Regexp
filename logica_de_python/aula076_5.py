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

p1 = {
    "nome": "Vinicius Oliveira", 
    "sobrenome": "Barbosa",

}

# print(p1["nome"])
# print(p1.get("nome", "Não existe")) # por padrão caso não tenha o a chave solicitada retorna "None" ou você colocar o valor que deseja retorna
"""
nome  = p1.pop("nome") # ele remove a chave e o valor do dicionario e retorna ele podendo adicionar é uma variavel
print(nome)
print(p1)
"""
"""
ultima_chave  = p1.popitem() # ele remove a ultima chave e o valor do dicionario e retorna ele podendo adicionar é uma variavel
print(ultima_chave)
print(p1)
"""

"""
p1.update({ # ele atualiza o valor da chave, com o valor colocado e tambem pode adicionar uma nova chave
    "nome": "Novo valor",
    "idade": 30
})
"""
# outra forma de ultilizar update
# p1.update(nome="Novo valor", idade=30)

# mais outra forma ultilizando uma tupla
tupla = ("nome", "Novo valor"), ("idade", 30),
lista = ["nome", "Novo valor"], ["idade", 30],
# p1.update(tupla)
p1.update(lista)
print(p1)