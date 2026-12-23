# groupby - agrupando valores (itertools)

from itertools import groupby

alunos = [
    {'nome': 'Luiz', 'nota': 'A'},
    {'nome': 'Letícia', 'nota': 'B'},
    {'nome': 'Fabrício', 'nota': 'A'},
    {'nome': 'Rosemary', 'nota': 'C'},
    {'nome': 'Joana', 'nota': 'D'},
    {'nome': 'João', 'nota': 'A'},
    {'nome': 'Eduardo', 'nota': 'B'},
    {'nome': 'André', 'nota': 'A'},
    {'nome': 'Anderson', 'nota': 'C'},
]

"""
alunos = ["a", "a", "a", "a", "a", "b", "c", "a"]

grupos = groupby(sorted(alunos)) # para o groupby agrupar ele precisa esta com os dados organisado em ordem

for chave, grupo in grupos:
    print(chave)
    print(list(grupo))
"""

def ordena(aluno):
    return aluno["nota"]
alunos_agrupado = sorted(alunos, key=ordena)

grupos =  groupby(alunos_agrupado, key=ordena)

for chave, grupo in grupos:
    print(chave)
    for aluno in grupo:
        print(aluno)