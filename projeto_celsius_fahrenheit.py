#Conversor de temperaturas. Celsius a Fahrenheit ou Fahrenheit a Celsius

def celsius_para_fahrenheit(celsius):
    return (celsius * 9/5) +32
def fahrenheit_para_celsius(fahrenheit):
    return (fahrenheit -32) *5/9

def menu():
    print("Bem-vindos ao conversor")
    print("Escolha uma opção")
    print("1- Converter de Celsius para Fahrenheit")
    print("2- Converter de Fahrenheit para Celsius")
    print("3- Sair")

def conversor_temperaturas():
    menu()
    opcao=input("Digite a opção desejada (1/2/3):")

    if opcao == "1":
        celsius=float(input("Digite a temperatura em Celsius:"))
        fahrenheit= celsius_para_fahrenheit(celsius)
        print(f"{celsius:.2f}C é equivalente a {fahrenheit:.2f}")
    elif opcao == "2":
        fahrenheit=float(input("Digite a temperatura em Celsius:"))
        celsius=fahrenheit_para_celsius(fahrenheit)
        print(f"{fahrenheit:.2f}F é equivalente a {celsius:2f}C")
    elif opcao == "3":
        print("Obrigado por usar nosso Conversor de temperatura")
    else:
        print("Opção invalida, digite 1/2/3.")
conversor_temperaturas()
