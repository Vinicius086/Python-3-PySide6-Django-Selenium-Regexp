"""
Iterando strings com whiles
"""


nome = 'Vinicius Oliveira'

tamanho_nome = len(nome)
# print(nome)
print(tamanho_nome)
# print(nome[4])

i = 0
nova_string = ""
while i < tamanho_nome:
    nova_string += f'*{nome[i]}'
    i += 1

nova_string += '*'

print(nova_string)