"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF
multiplicando cada um dos valores por uma
contagem regressiva começando de 10

Ex.:  746.824.890-70 (746824890)
   10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0
   70  36 48 56 12 20 32 27 0

Somar todos os resultados: 
70+36+48+56+12+20+32+27+0 = 301
Multiplicar o resultado_digito_1 anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado_digito_1 anterior for maior que 9:
    resultado_digito_1 é 0
contrário disso:
    resultado_digito_1 é o valor da conta

O primeiro dígito do CPF é 7
"""

CPF = '746.824.890-70'

CPF_limpo = CPF.replace(".","").replace("-","")
nove_digitos = CPF_limpo[:9]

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

print(resultado_digito_1)