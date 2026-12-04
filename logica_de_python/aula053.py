"""
enumerate - enumera iteráveis (índices)
"""

lista = ["Maria", "Helena", "Luiz"]
lista.append("Vinicius")

"""
lista_enumerada = enumerate(lista) # -> nesse metodo o enumerate só funciona com o loop for uma vez apois execultado fica vasio
print(next(lista_enumerada))

for item in lista_enumerada:
    print(item)

for item in lista_enumerada: # -> o variavel lista_enumerada esta vazia
    print(item)
"""

"""
for item in enumerate(lista): # colocando o enumerate direto no loop ele sem criara um novo e não tera problema de acabar
    print(item)

print()
for item in enumerate(lista): 
    print(item)

print()
for item in enumerate(lista): 
    print(item)
"""


for item in enumerate(lista):
    a, b = item
    print(a, b)

print()
for indice, nome in enumerate(lista): # -> outra forma de chegar no mesmo resultado
    print(indice, nome)

