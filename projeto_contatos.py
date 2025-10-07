def exibir_contatos(contatos):
    if not contatos:
        print("\nA agenda está vazia...\n")
    else:
        for i, contato in enumerate(contatos,start=1):
            nome, telefone , email=contato
            print(f"{i}. Nome:{nome}, Telefone:{telefone}, Email:{email}.")

def adicionar_contatos(contatos):
    nome= input("Digite o seu nome: ")
    telefone=input("Digite o seu telefone: ")
    email=input("Digite o seu Email: ")

    novo_contato=(nome,telefone,email)
    return contatos + (novo_contato,)

def main():
    contatos=()

    while True:
        print("Menu de Agenda")
        print("1.Exibir contatos")
        print("2.Adicionar contatos") 
        print("3.Sair")

        opcao=input("Escolha sua opção:")

        if opcao == "1":
            exibir_contatos(contatos)
        elif opcao== "2":
            contatos=adicionar_contatos(contatos)
        elif opcao == "3":
            print("Encerrando programa...")
            break 

        else:
            print("Opção invalida, tente novamente.")


if __name__=="__main__":
    main()