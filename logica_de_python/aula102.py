# Variáveis livres + nonlocal
"""
print(globals()) # exibe todas as variaveis globais no codigo
def fora(x):
    a = x

    def dentro():
        # print(locals()) # ser vara ver as variaveis local do codigo
        # print(dentro.__code__.co_freevars) # esse codigo verifica se uma variavel é livre
        return a
    
    return dentro

dentro1 = fora(10)
dentro2 = fora(20)

print(dentro1())
print(dentro2())
"""

def concatenar(string_inicial):
    valor_final = string_inicial

    def interna(valor_a_concatenar=""):
        nonlocal valor_final # com esse metodo a variavel "valor_final" pode ser sim ultilizado nesse escopo de função
        valor_final += valor_a_concatenar
        return valor_final

    return interna


c = concatenar("a")
print(c("b"))
print(c("c"))
print(c("d"))
final= c()
print(final)