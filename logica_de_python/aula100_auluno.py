# Exercícios
# Aumente os preços dos produtos a seguir em 10%
# Gere novos_produtos por deep copy (cópia profunda)
import copy

produtos = [
    {'nome': 'Produto 5', 'preco': 10.00},
    {'nome': 'Produto 1', 'preco': 22.32},
    {'nome': 'Produto 3', 'preco': 10.11},
    {'nome': 'Produto 2', 'preco': 105.87},
    {'nome': 'Produto 4', 'preco': 69.90},
] 

for dic in produtos:
    print(dic)
    # print(dic["preco"])
    dic['preco'] = dic["preco"] * 1.10
    # print(dic['preco'])
    # print()

print()

for dic in produtos:
    print(dic)


novo_produtos = copy.deepcopy(produtos)

"""
print()
for dic in produtos:
    # print(dic["preco"])
    dic['preco'] = dic["preco"] * 1.10

for dic in produtos:
    print(dic)

print()
for dic in novo_produtos:
    print(dic)
"""
# Ordene os produtos por nome decrescente (do maior para menor)
# Gere produtos_ordenados_por_nome por deep copy (cópia profunda)
produtos_ordenados_por_nome = copy.deepcopy(sorted(produtos, key=lambda item: item['nome'], reverse=True))
print()
for dic in produtos_ordenados_por_nome:
    print(dic)
# Ordene os produtos por preco crescente (do menor para maior)
# Gere produtos_ordenados_por_preco por deep copy (cópia profunda)

produtos_ordenados_por_preco = copy.deepcopy(sorted(produtos, key= lambda item: item["preco"]))
print()
for dic in produtos_ordenados_por_preco:
    print(dic)