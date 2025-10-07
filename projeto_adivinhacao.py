#Gerar um número aleatorio
#Tentar adivinhar o número
#Acertou, ganhou , possui 3 tentativas.

import random

def jogo_adivinhacao():
    print("Bem-vindo ao jogo de adivinhação.")
    print("Adivinhe um número de 1 a 50!")
    #Gerar um número aleatorio
    numero_secreto=random.randint(1,50)
    #Variaveis que vão ajudar a contabilizar as jogadas
    tentativas=0
    acertou=False

    while not acertou:
        palpite=int(input("Digite seu palpite: "))
        tentativas+=1

        #verificar tentativas 
        if palpite == numero_secreto:
            print(f"Parabéns, você acertou o número secreto {numero_secreto} em {tentativas} tentativas.")
            acertou=True
        elif palpite< numero_secreto:
            print("O número secreto é maior, tente novamente.")
        else:
            print("O número secreto é menor, tente novamente.")



if __name__ == "__main__":
    jogo_adivinhacao()