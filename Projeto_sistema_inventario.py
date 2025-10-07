#Inventario
#1 Cadastrar novos produtos
#2 Atualizar a quantidade
#3 Consultar Estoques

def exibir_menu():
    print("------------Sistema de Inventário-----------")
    print("\n1- Adicionar produto")
    print("\n2- Atualizar a quantidade de um produto")
    print("\n3- Consultar Estoque")
    print("\n4- Sair")

    return input("\nEscolha uma opção: ")

def adicionar_produto(inventario):
    produto=input("Digite o nome do produto: ")

    if produto in inventario:
        print(f"O produto {produto} já está cadastrado...")
    else:
        quantidade=int(input("Digite a quantidade inicial do produto:"))

        inventario[produto] = quantidade
        print(f"O produto {produto} foi adicionado")
def atualizar_quantidades(inventario):
    produto=input("Digite o nome do produto para atualizar: ")

    if produto not in inventario:
        print(f"O produto não existe...")
    else:
        quantidade=int(input("Digite a quantidade atual do produto:"))

        inventario[produto] = quantidade
        print(f"O produto {produto} foi atualizado") 

def consultar_estoques(inventario):
    if not inventario:
        print("O estoque está vazio")
    else:
        print("-------Estoque Atual--------")
        for produto,quantidade in inventario.items():
            print(f"{produto}:{quantidade} unidades")


def menu():
    inventario={}

    while True:
        opcao=exibir_menu()

        if opcao == "1":
            adicionar_produto(inventario)
        elif opcao == "2":
           atualizar_quantidades(inventario)
        elif opcao =="3":
           consultar_estoques(inventario)
        elif opcao == "4":
            print("Encerrando programa....")
            break
        else:
            print("Tentativa invalida , tente novamente com as opções acima.")

if __name__=="__main__":
    menu()