"""
Argumentos nomeados e não nomeados em funções Python
Argumento nomeado tem nome com sinal de igual
Argumento não nomeado recebe apenas o argumento (valor)
"""

def soma(x, y, z):
    # Definição
    print(f"{x=} y={y} {z=}","|", "x + y + = ",x + y + z)

soma(1, 2, 3)
soma(y=2, z=3, x=1) # ultiliza o nome dos parametros para indica em qual poziçã vai cada número
# soma(1, y = 2, 3) # se eu passar um argumento na e um dos valores todos os valores apos ele deve ter argumento