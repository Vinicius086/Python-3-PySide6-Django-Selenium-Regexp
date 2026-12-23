def parametros_decorador(nome): # para pega os parametro do decorador
    def decorador(func): # para pegar a função
        print("Decoradora:", nome)

        def sua_nova_funcao(*args, **kwargs): # a função que sera execultada
            res = func(*args, **kwargs)
            final = f"{res} {nome}"
            return final
        return sua_nova_funcao
    return decorador


@parametros_decorador(nome="5")
@parametros_decorador(nome="4")
@parametros_decorador(nome="3")
@parametros_decorador(nome="2")
@parametros_decorador(nome="1")# sempre execulta de baixo para cima os decorares em cadeia
def soma(x, y):
    return x + y


dez_mais_cinco = soma(10, 5)
print(dez_mais_cinco)

