# from sys import path
# https://stackoverflow.com/questions/2386714/why-is-import-bad

# import aula099_package.modulo
# from aula099_package import modulo
# from aula099_package.modulo import soma_do_modulo

# print(*path, sep= "\n")
# print(soma_do_modulo(1, 2))
# print(aula099_package.modulo.soma_do_modulo(2, 3))

# from aula099_package.modulo import fala_oi,soma_do_modulo
# print(__name__)
# fala_oi() # Colocar o '()' só aqui caso contrario a fução ativara durante a importação do modulo

import aula099_package

# print(aula099_package.dobra(5))
print(aula099_package.soma_do_modulo(2, 3))
aula099_package.fala_oi()