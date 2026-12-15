# Execícios
# Crie funções que duplicam, triplicam e quadruplicam
# o número recebido como parâmetro.
"""
def criar_multiplicacao(numero, multiplicador):
    return numero * multiplicador

print(criar_multiplicacao(3, 4))
"""

def cria_multiplicador(multiplicador):
    def multiplicar(numero):
        return numero * multiplicador 
    return multiplicar

duplicar = cria_multiplicador(2)
triplicar = cria_multiplicador(3)
quadruplicar = cria_multiplicador(4)

print(duplicar(2))
print(triplicar(2))
print(quadruplicar(2))