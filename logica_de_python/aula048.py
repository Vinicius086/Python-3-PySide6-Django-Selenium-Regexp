"""
Lista em Python
Tipo list - Mutável
Suporta vários valores de qualquer tipo
Conhecimento reutilizáveis - índices e fatiamento
Métodos puteis: append, insert, pop, del, clear, extend, +
"""

#        +01234
#        -54231
string = "ABCDE" # 5 Caracteres
# lista = [123, True, "Vinicius Oliveira", 1.2, []]
# print(lista)
# print(bool([])) # falsy
# print(lista, type(lista))

#        0    1      2                   3    4
#       -5   -4     -3                  -2   -1
lista = [123, True, "Vinicius Oliveira", 1.2, []]
lista[-3] = "Carla"
print(lista)
print(lista[2], type(lista[2]))