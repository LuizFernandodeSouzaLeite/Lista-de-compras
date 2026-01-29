import os

def menu():
    print("")
    print("=====[Lista de Compras]=====")
    print("[1]Cadastrar Item.")
    print("[2]Listar Item.")
    print("[3]Excluir Item.")
    print("[0]Sair do sistema.")
    print("============================")

compras = []
escolha = None

while escolha != 0:
    
    menu()

    try:

        #Escolha do Menu:
        escolha = int(input("\nEscolha o valor desejado: "))

        if escolha == 1:

            #Cadastro de item:
            repeticao = 's'
            novo_item = input("Digite o produto a ser adicionado: ")
            compras.append(novo_item)

            #Deseja adicionar mais itens:
            mais_item = input("Deseja adicionar mais itens? \n[s]im.\n[n]ão.\nResposta: ").lower()

            #Se sim:
            if mais_item == 's':

                while repeticao != 'n':

                    #Cadastro de +1 item:
                    novo_item = input("Digite o produto a ser adicionado: ")
                    compras.append(novo_item)

                    #Adicionar mais itens?
                    repeticao = input("Deseja adicionar mais itens? \n[s]im.\n[n]ão.\nResposta: ").lower()

            #Se:
            elif mais_item == 'n':
                print("A sua lista de compras atualmente é:\n")
                for i, item in enumerate(compras):
                    print("[{}] -> {}".format(i, item))

            else:
                print("Opção inválida.")
                print("A sua lista de compras atualmente é:\n")
                for i, item in enumerate(compras):
                    print("[{}] -> {}".format(i, item))

            os.system('cls')
            
        elif escolha == 2:

            #Listar itens:
            if compras != []:

                print("A sua lista de compras atualmente é:\n")

                for i, item in enumerate(compras):
                    print("[{}] -> {}".format(i, item))

            else:
                print("Não há itens cadastrados.")

        elif escolha == 3:
            
            excluir_mais = 's'

            if compras != []:

                print("A sua lista de compras atualmente é:\n")

                for i, item in enumerate(compras):
                    print("[{}] -> {}".format(i, item))

                try:

                    exclusao = int(input("Qual o item deseja remover?\n!Leve em conta o valor numérico do item!\nResposta: "))
                    del compras[exclusao]

                    excluir_mais = input("Deseja excluir mais itens?\n[s]im.\n[n]ão.\nResposta: ").lower()

                    if excluir_mais == 's':

                        while excluir_mais == 's' and compras != []:

                            print("A sua lista de compras atualmente é:\n")

                            for i, item in enumerate(compras):
                                print("[{}] -> {}".format(i, item))

                            exclusao = int(input("Qual o item deseja remover?\n!Leve em conta o valor numérico do item!\nResposta: "))
                            del compras[exclusao]

                            excluir_mais = input("Deseja excluir mais itens?\n[s]im.\n[n]ão.\nResposta: ").lower()

                    elif excluir_mais == 'n':
                        print("A sua lista de compras atualmente é:\n")

                        for i, item in enumerate(compras):
                            print("[{}] -> {}".format(i, item))

                    else:
                        print("Valor inválido.")
                        print("A sua lista de compras atualmente é:\n")

                        for i, item in enumerate(compras):
                            print("[{}] -> {}".format(i, item))

                except (ValueError, IndexError):
                    print("valor inválido.")
                    continue


            else:
                print("Não há itens cadastrados!")
                continue
    
            os.system('cls')
            
        elif escolha == 0:
            continue

        else:
            print("Error: Valor inválido")
            continue

    except (ValueError):
        print("Opção inválida! Tente novamente.")
        continue

print("Saindo do sistema.")