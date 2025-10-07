def tabuada():
    print("Seja bem-vindo")
    print("Para fazer a tabuada de 1 a 10 informe o valor desejado.")
    try:
        numero=int(input("Digite o número: "))
        print(f"Exibindo a tabuada do número {numero}.")
        for i in range(1,11):
            print(f"{numero} x {i} = {numero*i}")
    except ValueError:
        print("Digite um número inteiro válido")

if __name__=="__main__":
    tabuada()
