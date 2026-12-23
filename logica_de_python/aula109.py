# Combinations, Permutations e Product - Itertools
# Combinação - Ordem não importa - iterável + tamanho do grupo
# Permutação - Ordem importa
# Produto - Ordem importa e repete valores únicos

from itertools import combinations, permutations, product

def print_iter(iterator):
    print(*list(iterator), sep="\n")
    print()


pessoas = [
    "João", "Joana", "Luiz", "Letícia",

]

camisetas = [
    ["Preta", "Branca"],
    ["P", "M", "G"],
    ["Masculino", "Ferminino", "Unisex"],
    ["Algodão", "Poliéster"]

]

# print(*list(combinations(pessoas, 2)), sep="\n")

# print_iter(combinations(pessoas, 2)) # esse dois serve para sabe a quantidade de itens que são juntado
# print_iter(permutations(pessoas, 2))

print_iter(product(*camisetas))