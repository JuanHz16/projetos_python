#Programa que  permita o usuário registrar, visualizar.
#Busque e exclua atividades ou notas em um arquivo de texto.

Nome_ARQUIVO="Projeto_registro.txt"

# Adicionar atividade
def adicionar_atividade():
    atividade =input("Digite a atividade que deseja salvar no arquivo:")
    with open(Nome_ARQUIVO, "a") as arquivo:
        arquivo.write(atividade + "\n")
    
    print("Atividade adicionada com sucesso!")
# Visualizar atividades
def visualizar_atividades():
    try:
        print("Lendo Arquivo....")
        with open(Nome_ARQUIVO, "r") as arquivo:
            atividades= arquivo.readlines()

            if atividades:
                print("=== Atividades Registradas ===")
                for i , atividade in enumerate(atividades,start=1):
                    print(f"{i}. {atividade}")

            else:
                print("Nenhuma atividade registrada...")

    except FileNotFoundError:
        print("Nenhuma atividade registrada ainda.")
# Buscar atividades

def buscar_atividade():
    termo=input("Digite o termo para buscar: ")

    try:
        print("Lendo Arquivo....")
        with open(Nome_ARQUIVO, "r") as arquivo:
            atividades= arquivo.readlines()

            resultados=[atividade.strip() for atividade in atividades if termo.lower() in atividade.lower()]

            if resultados:
                print("=== Resultados da busca ===")
                for i, resultado in enumerate(resultados,start=1):
                    print(f"{i}. {resultado}")
            else:
                print(f"Nenhuma atividade encontrada no termo {termo}")


    except FileNotFoundError:
        print("Nenhuma atividade registrada ainda.")

# Excluir atividade

def excluir_atividade():
    visualizar_atividades()

    try:
        
        with open(Nome_ARQUIVO, "r") as arquivo:
            atividades= arquivo.readlines()

        if atividades:
            indice=int(input("Digite o número da atividade que deseja excluir:"))

            if 1 <= indice <= len(atividades):
                atividade_excluida=atividades.pop(indice - 1)
                with open(Nome_ARQUIVO, "w") as arquivo:
                    arquivo.writelines (atividades)
                print(f"Atividade {atividade_excluida} com sucesso.")

            else:
                print("Número inválido. Nenhuma atividade foi excluida...")


        else:
            print("Nenhuma atividade encontrada...")

    except FileNotFoundError:
        print("Nenhuma atividade registrada ainda...")
    except ValueError:
        print("Entrada inválida, Digite um número válido...")

def menu_principal():

    while True:
        print("===Menu Principal===")
        print("1. Adicionar uma nova atividade.")
        print("2. Visualizar todas as atividades.")
        print("3. Buscar uma Atividade.")
        print("4. Excluir uma atividade.")
        print("5. Sair")

        opcao=input("Escolha uma opção:")

        if opcao == "1": 
            adicionar_atividade()
        elif opcao == "2":
            visualizar_atividades()
        elif opcao == "3":
            buscar_atividade()
        elif opcao == "4":
            excluir_atividade()
        elif opcao == "5":
            print("\nEncerrando programa....")
            break
        else:
            print("\nOpção invalida, tente novamente...")
if __name__=="__main__":
    menu_principal()