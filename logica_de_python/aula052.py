"""
Tipo tupla - Uma lista imutável
"""

'''
nomes = "Maria", "Helena", "Luiz"
nomes[1] = "outro"
print(nomes)
'''
nomes = ["Maria", "Helena", "Luiz"]
nomes = tuple(nomes)
print(nomes)
nomes = list(nomes)
print(nomes)
