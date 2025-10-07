#Calculadora
#Soma , divisão , subtração, multiplicação

#Jeito do curso
'''
def soma(a,b):
    return a+b

def subtracao(a,b):
    return a-b

def multiplicacao(a,b):
    return a*b

def divisao(a,b):
    if b == 0:
        return "Não é possivel dividir por zero..."
    return a/b


def Calculadora():
    print("-----------Seja Bem vindo a calculadora-----------")
    print("Selecione uma operação.")
    print("1- Para soma ")
    print("2- Para subtração")
    print("3- Para multiplicação")
    print("4- Para divisão ")
    print("5- Sair")

    while True:
        opcao=input("Digite o número da operação:")

        if opcao == "5":
            print("Encerrando programa....")
            break
        if opcao not in ["1","2","3","4"]:
            print("Opção invalida, tente novamente...")
            continue

        num1=float(input("Digite o primeiro número da operação:"))
        num2=float(input("Digite o segundo número da operação:"))

        if opcao== "1":
            print(f"\nResultado:{soma(num1,num2)}")
        elif opcao =="2": 
            print(f"\nResultado:{subtracao(num1,num2)}")
        elif opcao =="3":
            print(f"\nResultado:{multiplicacao(num1,num2)}")
        elif opcao =="4":
            print(f"\nResultado:{divisao(num1,num2)}")




if __name__=="__main__":
    Calculadora()




'''









# meu jeito

def exibir_menu():
    print("-----------Seja Bem vindo a calculadora-----------")
    print("Sele cione uma operação.")
    print("1- Para soma ")
    print("2- Para subtração")
    print("3- Para multiplicação")
    print("4- Para divisão ")
    print("5- Sair")
    
    return input("Digite a opção:")

def soma():
    a=float(input("Digite o primeiro número: "))
    b=float(input("Digite o segundo número: "))

    return a+b

def subtracao():
    a=float(input("Digite o primeiro número: "))
    b=float(input("Digite o segundo número: "))

    return a-b

def multilplicacao():
    a=float(input("Digite o primeiro número: "))
    b=float(input("Digite o segundo número: "))

    return a*b

def divisao():
    a=float(input("Digite o primeiro número: "))
    b=float(input("Digite o segundo número: "))
     
    if b == 0:
        return "Não é possivel dividir por zero"
    return a/b
def main():
    
    while True:
        opcao=exibir_menu()
        if opcao== "1":
            print(f"\nResultado:{soma()}")
        elif opcao =="2": 
            print(f"\nResultado:{subtracao()}")
        elif opcao =="3":
            print(f"\nResultado:{multilplicacao()}")
        elif opcao =="4":
            print(f"\nResultado:{divisao()}")
        elif opcao =="5":
            print("Encerrando o programa....")
            break
        else:
            print("\nOpção invalida, tente novamente")



if __name__ == "__main__":
    main()
