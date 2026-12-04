"""
Faça uma lista de compra com listas
O usuário deve ter a posibilidade de 
inserir, apagar e listar valores de sua lista
Não permita que o program quebre com 
erros de índices inexistentes na lista 
"""
import os
lista = []

while True:
    
    while True:
        acao = input("Digite o numero da ação que deseja execultar: \n1. Adicionar item da lista \n2. Apagar item da lista \n3. Mostra lista \n0. Para Sair\n\nDigite o numero: ")
        
        if acao.isdigit:
            if acao in ['1','2','3','0']:
                acao = int(acao)
                break
            else:
                os.system('cls')
                print("Digite apenas numeros da lista")
                print()
                continue
        else:
            os.system('cls')
            print("Digite apenas numeros inteiro")
            print()
            continue

    print()
    if acao == 1:
        while True:
            avalidar_letras = True
            sair = False
            os.system('cls')
            lista.append(input("Informa o intem que deseja adicionar: "))
            print()
            while avalidar_letras:
                os.system('cls')
                continua = input("Deseja adicionar outro item [S]para sim e [N]para não: ").lower()
                print()
                if continua == "s":
                    break

                elif continua == "n":
                    os.system('cls')
                    avalidar_letras = False
                    sair = True

                else:
                    os.system('cls')
                    print("Ação não encontrada")
                    print()

            if sair:
                break

    elif acao == 2:
        if lista:
            os.system('cls')
            numero = input("Insira o numero do item para remover: ")
            print()
            while True:
                if numero.isdigit:
                    numero = int(numero)

                    if numero <= len(lista):
                        lista.pop(numero)
                        break

                else:
                    os.system('cls')
                    print("Digite um numero que estaja de acordo com a quantidade de itens da lista")
                    print()
        else:
            os.system('cls')
            print("A lista se encontra vazia")
            print()

    elif acao == 3:
        if lista:
            os.system('cls')
            for indice, item in enumerate(lista):
                print(indice, item)

            print()
        else:
            os.system('cls')
            print("Lista vasia")
            print()

    elif acao == 0:
        break

    else:
        os.system('cls')
        print("Valor incerido não contem na opções")
        print()