"""
args - Argumentos não nomeados
* - * args (empacotamento e desempacotamento)
"""

# Lembret-te de desempacotamento
x, y, *resto = 1, 2, 3, 4
# print(x, y, resto)

# def soma(x, y):
#     return x + y


# print(1)

def soma(*args):
    total = 0
    for numero in args:
        total += numero

    return total


soma1_2_3 = soma(1, 2, 3)
# print(soma1_2_3)

soma4_5_6 = soma(4, 5, 6)
# print(soma4_5_6)

numeros = 1, 2, 3, 4, 5, 6, 7, 78, 10
outra_soma = soma(*numeros)
print(outra_soma)

# print(sum(1, 2, 3, 4, 5, 6, 7, 78, 10))
print(*numeros)