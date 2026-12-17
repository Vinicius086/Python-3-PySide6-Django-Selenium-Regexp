import sys

# Generator expression, Iterables e Iterators em Python
iterable = ["Eu", "Tenho", "__iter__"]
# iterator = iterable.__iter__()# tem __iter__ e __next__
iterator = iter(iterable)

"""
print(next(iterator)) # esse valor pula para o proximo item da lista
print(next(iterator))
print(next(iterator))
# print(next(iterator)) # se esse ultimo for execultado ele dara falha pois ja correl todos os valores da lista
"""

lista = [n for n in range(1000000)]
generator = (n for n in range(1000000))
print(sys.getsizeof(lista))
print(sys.getsizeof(generator))
