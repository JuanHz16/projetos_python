def comparar_listas(lista1,lista2):
    conj1=set(lista1)
    conj2=set(lista2)

    #Interseção, diferença inversa,diferença simétrica
    em_ambas=conj1 & conj2
    somente_lista1=conj1 - conj2
    somente_lista2=conj2 - conj1
    em_uma_ou_em_outra=conj1 ^ conj2

    print("---------COMPARAÇÃO DE LISTAS----------")
    print(f"Alunos em ambas as listas: {em_ambas}\n")
    print(f"Alunos  somente a primeira lista: {somente_lista1}\n")
    print(f"Alunos somente na segunda lista: {somente_lista2}\n")
    print(f"Alunos que estão em apenas uma das listas: {em_uma_ou_em_outra}\n")


def main():
    print("Bem vindo ao programa de Comparação de Listas de Alunos")
    print("Digite o nomes dos alunos, e os separe por virgula ")

    lista1=input("Digite o nome da primeira lista: ").split(",")
    lista2=input("Digite o nome da segunda lista: ").split(",")
    
    #Remover espaços em brancos
    lista1=[aluno.strip() for aluno in lista1]
    lista2=[aluno.strip() for aluno in lista2]

    comparar_listas(lista1,lista2)

if __name__=="__main__":
    main()