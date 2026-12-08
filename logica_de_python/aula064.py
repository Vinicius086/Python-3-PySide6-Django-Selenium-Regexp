import random

nove_digitos = ''
for i in range(9):
    nove_digitos += str(random.randint(0, 9))

soma_resulatado_digito_1 = 0
calculo_digito_1 = 10

"""
# outra forma de fazer
for i in range(9):
    soma_resulatado_digito_1 += int(nove_digitos[i])*(calculo_digito_1)
    calculo_digito_1 -= 1
"""

for digito in nove_digitos:
   soma_resulatado_digito_1 += int(digito) * calculo_digito_1
   calculo_digito_1 -= 1


resto_por_11_digio_1 = (soma_resulatado_digito_1 * 10) % 11


resultado_digito_1 = resto_por_11_digio_1 if resto_por_11_digio_1 <= 9 else 0

# print(resultado_digito_1)

# ========================================== Calculo do segundo digito =========================================================================

cpf_com_digito = f'{nove_digitos}{resultado_digito_1}'

contagem_2 = 11
soma_digito_2 = 0
validar = 0
for digito in cpf_com_digito:
    soma_digito_2 += int(digito) * contagem_2
    contagem_2 -= 1

resultado_resto_multi = (soma_digito_2 * 10) % 11

resultado_digito_2 = resultado_resto_multi if resultado_resto_multi < 9 else 0
# print(resultado_digito_2)
cpf_gerado_pelo_calculo = f"{nove_digitos}{resultado_digito_1}{resultado_digito_2}"

print(cpf_gerado_pelo_calculo)

