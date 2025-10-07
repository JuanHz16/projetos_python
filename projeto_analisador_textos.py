#Analisador de texto
#Recebe textos
#Determinha quantas: palavras, caracteres e linhas o texto tem:

def analisador_texto(texto):
    #contar linhas
    linhas=texto.splitlines()
    numero_de_linhas=len(linhas)

    #contar palavras
    palavras=texto.split()
    numeros_palavras = len(palavras)

    #contar caracteres
    numero_de_caracteres= len(texto)

    return numero_de_linhas,numeros_palavras, numero_de_caracteres
def main():
    print("Seja bem-vindo ao analisador de textos!")
    print("Digite  o seu texto abaixo, e para finalizar pressione Enter duas vezes.")

    #Entrada de texto
    texto=""
    while True:
        linha=input()
        #condição de encerramento 
        if linha=="":
            break
        texto+=linha + "\n"
    
    linhas,palavras,caracteres= analisador_texto(texto)

    print("Resultado análise:")
    print(f"Número de linhas: {linhas}")
    print(f"Número de palavras: {palavras}")
    print(f"Número de caracteres: {caracteres}")

if __name__=="__main__":
    main()