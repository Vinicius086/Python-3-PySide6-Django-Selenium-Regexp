# Empacotamento e desempacotamento de dicionários
a, b = 1, 2
a, b = b, a # dessa forma consegue inverte os valores de a para b e de b para a
# print(a, b)

pessoa = {
    'nome': 'Aline',
    'sobrenome': 'Souza',
}

# a = pessoa # dessa forma desempacota com as chaves sendo adicionado nas variaveis, sendo não obrigado a quantidade de chaves que o dicionario possui ser igual a quantidade de variavel
# print(a)

# a, b = pessoa.values() # assim desempacota os valores das chaves nas variavel
# print(a, b)
"""
(a1, a2), (b1, b2) = pessoa.items() # dessa forma desempacota tamto a chave como o valor nas variaveis 
print(a1, a2)
print(b1, b2)


for chave, valor in pessoa.items():
    print(chave, valor)
"""

dados_pessoa = {
    'idade': 16,
    'Altura': 1.6
}

pessoa_completa = {**pessoa, **dados_pessoa}
# print(pessoa_completa)

# args e kwargs
# args (já vimos)
# kwargs - keyword arguments (argumentos nomeados)

def mostro_arguentos_nomeados(*args, **kwargs):
    print("Não nomeados: ", args)
    # print(kwargs)
    for chave, valor in kwargs.items():
        print(chave, valor)

"""
mostro_arguentos_nomeados(1, 2, nome="joana", qlq=123) # são esse que não possui chave
mostro_arguentos_nomeados(pessoa_completa)
"""

configuracao = {
    "args1": 1,
    "args2": 2,
    "args3": 3,
    "args4": 4,
}

mostro_arguentos_nomeados(**configuracao)