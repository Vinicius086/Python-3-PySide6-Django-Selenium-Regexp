"""
Escopo de funções em Python
Escopo significa o local onde aquele código pode atingir.
Existe o escopo global e local.
O escopo global é o escopo onde todo o código é alcançavel.
O escopo local é o escopo onde apenas nomes do mesmo local
podem ser alcançados.
"""

x = 1 # 'x' DO ESCOPO GLOBAL
def escopo():
    global x # esse argumento antes 'x' serve para informa que o x que estamso editandão é o 'x' da variavel global
    x = 10 # 'x' do escopo local ele não é o mesmo 'x' do lado de fora do escopo não
    # x = 1 # o 'x' dento da função só pode ser acessado dentro dela

    def outra_funcao():
        x = 11 # esse 'x' pertence apenas a função outra_funcao()
        y = 2
        print(x, y)

    outra_funcao()
    print(x)

# x = 1 # Já o 'x' defora pode ser acessado pela função contanto que ele esteja antes de chamar ela
print(x) # demostrando que o 'x' do escopo globa é diferente do escopo local
escopo()
print(x) # mesmo 'x' sendo execultado apois a função que possui um x proprio ele nao perdeu a sua posição

# x = 1 # se o 'x' fosse aqui em baixo ele não funcionaria

