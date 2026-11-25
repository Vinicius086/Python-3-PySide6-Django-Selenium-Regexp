# por padrão o separador é um espaço e o finala da linha ele salta ela
print(12, 34)
print(56, 78)

# ultilizando a função 'sep=' para midificar o separador
print(12, 34, sep="-")
print(56, 78, sep='-')

# ultilizando a função 'end' para midificar o final da linha
# ao coloca qualquer argumento ele já perde  a propiedade de saltar a linha a não ser que coloque
print(9, 18, sep="-", end='/') 
print(36, 48, sep='-')
print(1, 4,sep='-')
