"""
Introdução ao desempacotamento
"""
# nome1, *resto = ["Maria", "Helena", "Luiz"]
# print(nome1, resto)

_, nome2, *_ = ["Maria", "Helena", "Luiz"] # o _ serva para indicar que não vou mais ultilizar essa variavel
print(nome2)