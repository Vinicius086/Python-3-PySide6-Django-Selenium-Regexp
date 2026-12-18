# Introdução às Generator functions em Python
# generator = (n for n in range(1000000))

"""
def generator(n=0):
    yield 1 # o metodo yield serve para pausar a função
    print("continuando...")
    yield 2
    print("Mais uma...")
    yield 3
    print("Vou terminar")
    return "ACABOU
"""

def generator(n=0, maximum=10):
    while True:
        yield n
        n += 1

        if n > maximum:
            return
        

gen = generator(maximum=1000000) # pode ultilizar n= e o valor que é parainiciar
"""
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
"""

for n in gen:
    print(n)