class Aluno:
    def __init__(self,nome,idade,matricula):
        self.nome=nome
        self.idade=idade
        self.matricula=matricula

    def __str__(self):
        return f"Matricula:{self.matricula},Nome:{self.nome},Idade:{self.idade}"
    
class SistemaCadastro():
    def __init__(self):
        self.alunos=[]

    def cadastra_alunos(self):
        nome=input("Digite o nome do aluno:")
        idade=input("Digite  a idade do aluno:")
        matricula=input("Digite o número da matraticula do aluno:")

        aluno =Aluno(nome,idade,matricula)
        self.alunos.append(aluno)

        print(f"Aluno {nome} adicionado com sucesso!")

    
    def listar_alunos(self):
        if not self.alunos:
            print("Nenhum Aluno encontrado...")
        else:
            print("=== Lista de alunos ===")
            for aluno in self.alunos: 
                print(aluno)

    def buscar_aluno(self):
        matricula=input("Digite o número da matricula do aluno que deseja encontrar:")
       
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                print("=== Aluno encontrado ===")
                print(aluno)
                return
        print("Aluno Não encontrado!")
        
    
    def menu(self):
        while True:
            print("=== Menu Sistema De Cadastro ===")
            print("1. Cadastrar Aluno")
            print("2. Exibir Alunos")
            print("3. Buscar Alunos")
            print("4. Sair")

            opcao= input("Selecione uma opção:")

            if opcao =="1":
                self.cadastra_alunos()
            elif opcao =="2":
                self.listar_alunos()
            elif opcao =="3":
                self.buscar_aluno()
            elif opcao == "4":
                print("Encerrando o programa ......")
                break
            else:
                print("Opcão invalida, tente novamente...")



if __name__=="__main__":
    sistema=SistemaCadastro()

    sistema.menu()