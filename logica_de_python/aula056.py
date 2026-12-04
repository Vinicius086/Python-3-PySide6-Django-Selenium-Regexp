"""
split e join com list e str
split - divide uma string
join - une uma string
"""

frase = "   Olha só que   ,   coisa interessante   "
lista_palavras = frase.split()
print(lista_palavras)
print()

lista_com_espaço = frase.split(',')
print(lista_com_espaço)
print()

for i, frase in enumerate(lista_com_espaço):
    print(lista_com_espaço[i].strip())

print(lista_com_espaço)

# auterando o valor da lista
print()
lista_sem_espaço = []
for i, frase in enumerate(lista_com_espaço):
    lista_sem_espaço.append(lista_com_espaço[i].strip())
print("Frase crua")
print(lista_com_espaço)

print("Lista como os espaços removidos")
print(lista_sem_espaço)
print()

# join
frase_unidas = '-'.join("abc")
print(frase_unidas)
print()

frase_unidas = ", ".join(lista_sem_espaço)
print(frase_unidas)