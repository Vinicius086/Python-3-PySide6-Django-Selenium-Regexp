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
"""

lista = [123, True, "Vinicius Oliveira", 1.2, []]
lista[-3] = "Carla"
print(lista)
print(lista[2], type(lista[2]))

"""

###########################################################################################################

"""
Listas em Python
Tipo list - Mutável
Suporta vários valores de qualquer tipo
Conhecimentos reutilizáveis - índices e fatiamento
Métodos úteis:
    append - Adiciona um item ao final
    insert - Adiciona um item no índice escolhido
    pop - Remove do final ou do índice escolhido
    del - apaga um índice
    clear - limpa a lista
    extend - estende a lista
    + - concatena listas
Create Read Update   Delete
Criar, ler, alterar, apagar = lista[i] (CRUD)
"""

"""
lista = [10, 20, 30, 40]
print(lista,"\n")
print(lista[2],"\n")

lista[2] = 300
print(lista,"\n")

del lista[2]
print(lista,"\n")

lista.append(50)
lista.append(60)
lista.append(70)
print(lista,"\n")

ultimo_valor = lista.pop()
print(lista,"o ultimo removido:", ultimo_valor, "\n")

print(lista,"\n")
removido = lista.pop(3)
print(lista, "Removido:", removido, "\n")

"""

"""
lista = [10, 20, 30, 40]
lista.append("Vinicus")
nome = lista.pop()
lista.append(1233)
del lista[-1]
#print(lista, nome)
# print(lista, lista.pop())
# lista.clear()
lista.insert(0, 5)
print(lista)
"""

"""
lista_a = [1, 2, 3]
lista_b = [4, 5, 6]
lista_c = lista_a + lista_b
lista_a.extend(lista_b)
print(lista_a)
"""

'''
Cuidados com dados mutáveis
 = - copiando o valor (imutáveis)
 = - aponta para o mesmo valor na memória (mutável)
 '''

lista_a = ['Vinicius', "Maria", 1, True, 1.2]
lista_b = lista_a.copy()

lista_a[0] = 'Qualquer valor'
print(lista_a)
print(lista_b)