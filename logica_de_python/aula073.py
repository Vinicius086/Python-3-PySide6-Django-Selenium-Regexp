"""
Higher Order Functions
Funções de primeira classe
"""

def suadacao(msg, nome):
    return f"{msg}, {nome}!"


def executa(funcao, *msg):
    return funcao(*msg)


print(executa(suadacao, "Bom dia!", "Luiz"))
print(executa(suadacao, "Bom dia!", "Vinicius"))
print(executa(suadacao, "Bom dia!", "Maria"))