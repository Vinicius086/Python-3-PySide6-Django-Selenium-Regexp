"""
Iterável -> str, range, etc...
Iterador -> quem sabe entregar um valor por vez
next -> Me entregue o próximo valor
iter -> Me entregue seu iterador
"""

'''
texto = iter("Vinicius")

print(next(texto))
print(next(texto))
print(next(texto))
print(next(texto))
print(next(texto))
print(next(texto))
print(next(texto))
print(next(texto))
print(next(texto)) # esse ultimo ger um erro pois chegou o fim do string
'''

'''
texto = iter("Vinicius") # .__iter__()

print(next(texto))

'''

# for letra in texto
texto = 'Vinicius' # iterável
iteratador = iter(texto) # iterator

while True:
    try:
        print(next(iteratador))

    except StopIteration:
        break