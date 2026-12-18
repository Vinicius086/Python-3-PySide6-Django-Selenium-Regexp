# try, execpt, else e finally
# https://docs.python.org/pt-br/3/builtins/exceptions.html#built-in-exceptions
try:
    print("ABRIR ARQUIVO")
    8/0

except ZeroDivisionError as e:
    print(e.__class__.__name__)
    print("DIVIDIU POR ZERO")

else: # o else só funciona depois do execpt, quando não possui erro
    print("Não deu erro")

finally: # essa função ira sem per ira ser execultada mesmo não tendo error
    print("FECHAR ARQUIVO")

