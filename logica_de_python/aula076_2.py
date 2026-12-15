# Manipulando chaves e valores em dicionários

pessoa = {}


# pessoa["nome"] = "Vinicius Oliveira"

chave = "nome"
pessoa[chave] = "Vinicius oliveira"
pessoa["sobrenome"] = "Barbosa"

print(pessoa[chave])


pessoa[chave] = "Maria"
print(pessoa)

del pessoa["sobrenome"]
print(pessoa)
print(pessoa["nome"])

print(pessoa.get("sobrenome"))

if pessoa.get("sobrenome") is None:
    print("NÃO EXISTE")

else:
    print(pessoa["sobrenome"])

# print(pessoa["sobrenome"])