import re 

def validar_email(email):
    padrao= r"^[\w\.-]+@[\w\.-]+\.\w{2,4}$"
    if re.match(padrao,email):
        return True
    return False

def validar_Telefone(telefone):
    padrao=r"^\(\d{2}\) \d{4,5}-\d{4}$"
    
    if re.match(padrao,telefone):
        return True
    return False

def validar_cpf(cpf):
    
    padrao=r"^\d{3}\.\d{3}\.\d{3}\-\d{2}\$"

    if re.match(padrao,cpf):
        return True
    return False

def menu():
    while True:
        print("=== Validador de Dados ===")
        print("1. Validadar E-mail")
        print("2. Validadar Telefone")
        print("3. Validadar CPF")
        print("4.Sair")
    
        opcao=(input("Escolha uma das opções: "))

        if opcao == "1":
            email=input("\nDigite o Email a ser  validado: ")
            if validar_email(email):
                print("\nO email é valido...\n")
            else:
                print("\nEmail invalido...\n")
        elif opcao == "2":
            telefone=input("Digite o Telefone a ser Validado:")
            if validar_Telefone(telefone):
                print("\nTelefone Valido...\n")
            else:
                print("\nTelefone invalido....\n")
        elif opcao == "3":
            cpf=input("Digite o CPF a ser Validado:")
            if validar_cpf(cpf):
                print("\nCPF Valido...\n")
            else:
                print("\nCPF Invalido...\n")
        elif opcao == "4":
            print("Encerrando programa .....")
            break
        else:
            print("Opção invalida, tente novamente ....")

if __name__ == "__main__":
    menu()