# Execiocio - Sistema de perguntas e resposta

perguntas = [
    {
        'Pergunta': 'Quanto é 2+2?',
        'Opções': ['1', '3', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5*5?',
        'Opções': ['25', '55', '10', '51'],
        'Resposta': '25',
    },
    {
        'Pergunta': 'Quanto é 10/2?',
        'Opções': ['4', '5', '2', '1'],
        'Resposta': '5',
    },
]

questao = 1
acerto = 0
errada = 0
for bloco_questão in perguntas:
    print(f"{questao}){bloco_questão["Pergunta"]}")
    alternativa = ""
    for opcao in range(len(bloco_questão["Opções"])):
        print(f"{chr(97+opcao)}) {bloco_questão["Opções"][opcao]}")
        if bloco_questão['Opções'][opcao] == bloco_questão['Resposta']:
            correto = str(chr(97+opcao))

    reposta = input("Informe a aulternativa: ")
    print()

    if reposta == correto:
        print(f"Alternativa selecionada: {reposta}")
        print("Resposta correta✅")
        acerto += 1
    else:
        print(f"Alternativa selecionada: {reposta}")
        print("Resposta Errada❌")
        errada += 1

    questao += 1
    print()


print(f"Quantidade de acertos: {acerto}")
print(f"Quantidade de erros: {errada}")
print("Total de questões:", len(perguntas))