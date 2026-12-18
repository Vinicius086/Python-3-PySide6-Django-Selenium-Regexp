# raise - lançando exceções (erros)
# https://docs.python.org/pt-br/3/builtins/exceptions.html#built-in-exceptions

# print(123)
# raise ValueError("Deu erro") # esse função gera um erro conforme o que for adicionado na frente
"""
def divide(n, d):
    try:
        return n / d

    except ZeroDivisionError: # isso é um codigo redutante por o python já devolve esse erro sem precisar alterar
        raise # retorna o mesmo erro da exeção
"""

def nao_aceito_zero(d):
    if d == 0:
        raise ZeroDivisionError("Você esta tentando dividir por '0'")
    return True

def divide(n, d):
    tipo_n = type(n)
    if not isinstance(n, (float, int)):
        raise TypeError(
            f'"{n}" deve ser int ou float. ->'
            f'"{tipo_n.__name__}" enviado.'

        )

    tipo_d = type(d)
    if not isinstance(d, (float, int)):
        raise TypeError(
            f'"{d}" deve ser int ou float. ->'
            f'"{tipo_d.__name__}" enviado'

        )

    nao_aceito_zero(d)
    return n / d

print(divide("8", 0))