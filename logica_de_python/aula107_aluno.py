# Exercício - Unir listas
# Crie uma função zipper (como o zipper de roupas)
# O trabalho dessa função será unir duas
# listas na ordem.
# Use todos os valores da menor lista.
# Ex.:
# ['Salvador', 'Ubatuba', 'Belo Horizonte']
# ['BA', 'SP', 'MG', 'RJ']
# Resultado
# [('Salvador', 'BA'), ('Ubatuba', 'SP'), ('Belo Horizonte', 'MG')]

def maior(c, e):
    if len(c) < len(e):
        return c
    return e


def zipper(c, e):
    m = maior(c, e)
    # print(m)
    # print(len(m))
    cidade_estado = []
    for i in range(len(m)):
        cidade_estado.append((c[i], e[i]))

    return cidade_estado


cidades = ['Salvador', 'Ubatuba', 'Belo Horizonte']
estado = ['BA', 'SP', 'MG', 'RJ']

print(zipper(cidades, estado))