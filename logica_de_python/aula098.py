import importlib # ele ira recarega os moudulo importado

import aula098_m

print(aula098_m.variavel)

"""
for i in range(10):
    print(i)
    import aula098_m # o import só importa o modulo uma vez ele não repete a importação do mesmo modulo não
    
"""

for i in range(10):
    importlib.reload(aula098_m)
    print(i)

print("Fim")