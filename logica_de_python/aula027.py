"""
Fatiamento de string
 012345678
 olá mundo
-987654321
Fatiamento [i:f:p] [::]
Obs.: a função len retorna a qtd
de caracteres da str
"""

variavel = 'Olá mundo'
print(variavel[-9:-2])

print(len(variavel))

print(variavel[0:9:2]) # esse némero no final seria a quantidade de passo ouseja tipo os carecteres que é para pular

print(variavel[::-1])