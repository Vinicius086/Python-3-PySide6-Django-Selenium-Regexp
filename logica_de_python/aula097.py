# Entendendo os seus próprios módulos Python
# O primeiro módulo executado chama-se __main__
# Você pode importar outro módulo inteiro ou parte do módulo
# O Python conhece a pasta onde o __main__ está e as pastas
# abaixo dele.
# Ele não rechonece pastas e módulos acima do __main__ por 
# padrão
# O Python conhece todos os módulos e pacotes presentes
# nos caminhos de sys.path
"""

try:
    import sys
    # sys.path.append("") # dentro do parenteses informa u, caminho do modulo que deseja adicionar

except ModuleNotFoundError:
    ...

import aula097_m # esta modulo no momento não faz nada

print("Este módulo se chama", __name__) # o metodo __name__ serve para verifica quantos modulo esta ligado a esse arquivo
print(*sys.path, sep="\n")

"""

import aula097_m
from aula097_m import soma,Variavel_modulo

print("Este módulo se chama", __name__)
# print(aula097_m.Variavel_modulo)
print(Variavel_modulo)
print(soma(2, 3))
print(aula097_m.soma(3, 4))