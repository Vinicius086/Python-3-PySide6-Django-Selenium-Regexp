"""
Calculo do segundo dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF,
MAIS O PRIMEIRO DIGITO,
multiplicando cada um dos valores por uma
contagem regressiva começando de 11

Ex.:  746.824.890-70 (7468248907)
   11 10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0  7 <-- PRIMEIRO DIGITO
   77 40 54 64 14 24 40 36  0 14

Somar todos os resultados:
77+40+54+64+14+24+40+36+0+14 = 363
Multiplicar o resultado anterior por 10
363 * 10 = 3630
Obter o resto da divisão da conta anterior por 11
3630 % 11 = 0
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O segundo dígito do CPF é 0
"""

import re
import sys

cpf_usuario = '746.824.890-70'

# cpf_limpo = cpf_usuario.replace(".","").replace("-","")

cpf_limpo = re.sub(
    r'[^0-9]','',
    cpf_usuario
    )

"""
primeiro_caractere_entrada = cpf_limpo[0]
primeiro_caractere_entrada_repitido = primeiro_caractere_entrada * len(cpf_limpo)
"""
entrada_e_sequecia = cpf_limpo == cpf_limpo[0] * len(cpf_limpo)

if entrada_e_sequecia:
    print("Você envio valores sequenciais")
    sys.exit()

nove_digitos = cpf_limpo[:9]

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

"""
# outra forma de fazer
multi_por_10 = soma_resulatado_digito_1 * 10
resto_por_11_digio_1 = multi_por_10 % 11
"""

resto_por_11_digio_1 = (soma_resulatado_digito_1 * 10) % 11


"""
# Outra forma de faze
resultado_digito_1 = 0
if resto_por_11_digio_1 > 9:
    resultado_digito_1 = 0

else:
    resultado_digito_1 = resto_por_11_digio_1
"""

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

if cpf_usuario.replace(".","").replace("-","") == cpf_gerado_pelo_calculo:
    print(f"{cpf_usuario} é valido")

else:
    print("CPF invalido")

