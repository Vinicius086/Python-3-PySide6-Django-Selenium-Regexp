# Exercícios com funções

# Crie uma função que multiplica todos os argumentos
# não nomeados recebidos
# Retorne o total para uma variável e mostre o valor
# da variável.


def multiplicacao(*args):
    multiplicado = 1
    for numero in args:
        multiplicado *= numero

    return multiplicado

resultado = multiplicacao(1, 2, 3, 4, 5)
print(resultado)
# print(1*2*3*4*5)


# Crie uma função fala se um número é par ou impar.
# Retorne se o número é para ou impar.

def par_impar(numero):
    resultado = numero % 2 == 0
    if resultado:
        return f"{numero} é Par"

    return f"{numero} é Ímpar"

print(par_impar(2))
print(par_impar(3))
print(par_impar(15))
print(par_impar(16))