"""
Formatação básica de strings
s - string
d - int
f - float
.<número de digitos>f
x ou X - Hexadecimal
(Caractere)(><^)(quantidade)
> - Esquerda
< - Direita
^ - Centro
= - Força o número aparecer antes dos zeros
Sinal - + ou -
EX.: 0>-100,.1f
Conversion flags - !r !s !a
"""

variavel = 'ABC'
print(f"{variavel}")

print(f"{variavel: >10}")
print(f"{variavel: <10}.")
print(f"{variavel:$^10}.")

print(f"{1000.4873648123746:+,.1f}.") # por padrão só o numero negativo aparece o sina mais caso queira que o sinal do numero positivo apareça coloca o '+'
print(f"{1000.4873648123746:0=+10,.1f}.") # o sinal de igual força o sinal de '+' a fica no inicio dos 0 que estão afrente do número 

print(f"O Hexadecimal de 1500 é {1500:08X}")