"""
    Lista de compras:
    adicionar um item a lista
    remover item
    visualizar lista
    limpar lista
"""
def exibir_menu():
    print("Gerenciador de lista de compras.")
    print("1- Adicionar itens.")
    print("2- Remover itens.")
    print("3- Visualizar itens.")
    print("4- Limpar lista.")
    print("5- Sair.")

def adiciona_item(lista):
    item=input("\nDigite o nome do item:")
    lista.append(item)
    print(f"\n{item} adicionado com sucesso na lista.\n")

def visualizador_lista(lista):
    if not lista:
        print("\nA lista está vazia.\n")
    else:
        print("\nLista de compras")
        for i,item in enumerate(lista,start=1):
            print(f"{i}. {item}\n")
def remover(lista):
    if not lista:
        print("\nLista vazia\n")
    
    item=input("Digite o item que gostaria de remover: ")

    if item in lista:
        lista.remove(item)
        print(f"\nO item {item} foi removido da lista com sucesso.\n")
    else:
        print("\nO item não está na lista\n")
def limpar(lista):
    if not lista:
        print("\nLista vazia\n")
    else:
        lista.clear()
        print("\nA lista foi limpada com sucesso.\n")

def gerenciador_lista_de_compras():

    lista_compras=[]
    
    while True:
        exibir_menu()
        opcao=input("Escolha alguma opção: ")
        if opcao == "1":
            adiciona_item(lista_compras)
        elif opcao == "2":
            remover(lista_compras)
        elif opcao == "3":
            visualizador_lista(lista_compras)
        elif opcao == "4":
            limpar(lista_compras)
        elif opcao == "5": 
            print("Obrigado por utilizar a lista...")
            break
        else:
            print("Operação invalida, digite outro número.")

if __name__=="__main__":
   
    gerenciador_lista_de_compras()