# Dictionary Comprehension e set Comprehension
produto = {
    "nome": "Caneta Azul",
    "preco": 2.5,
    "categoria": "Escritório",

}

# print(produto.items())

dc = {
    chave: valor.upper()
    if isinstance(valor, str) else valor
    for chave, valor
    in produto.items()
    if chave != "categoria"

}

lista = [
    ("a", "valor a"),
    ("b", "valor a"),
    ("b", "valor a"),

]


dc = { # da para fazer com a função dict(e o nome da variavel)
    chave: valor
    for chave, valor in lista

}


# print(dc)

# print(dict(lista))

s1 = {2**i for i in range(10)}
print(s1)