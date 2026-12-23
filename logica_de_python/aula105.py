def fabrica_de_decoradores(a=None, b=None, c=None): # para pega os parametro do decorador
    def fabrica_de_funcao(func): # para pegar a função
        print("Decoradora 1")

        def aninhada(*args, **kwargs): # a função que sera execultada
            print("Parametros do decorador,", a, b, c)
            print("Aninhada")
            res = func(*args, **kwargs)
            return res
        return aninhada
    return fabrica_de_funcao


"""
def blablabla(a, b, c):
    print(a, b, c)
    return fabrica_de_funcao
"""


# @blablabla(1, 2, 3)
@ fabrica_de_decoradores(1, 2, 3)
def soma(x, y):
    return x + y


decoradora = fabrica_de_decoradores()
multiplica = decoradora(lambda x, y: x * y)

dez_mais_cinco = soma(10, 5)
dez_vezes_cinco = multiplica(10, 5)
print(dez_mais_cinco)
print(dez_vezes_cinco)