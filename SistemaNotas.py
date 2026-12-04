#Sistema de notas escolares com menu, cadastro, edição, deleção e listar.

print("-" * 37)
print("|  .: Sistema de Notas Escolares :. |")
print("-" * 37)

#Cria vetor e add valores para teste
alunos=[]
alunos.append("THOR")
alunos.append("HULK")
alunos.append("WOLVERINE")

notasAlunos=[]
notasAlunos.append([7,8,9]) #Notas do Thor
notasAlunos.append([6,8,7]) #Notas do Hulk
notasAlunos.append([5,6,9]) #Notas do Wolverine

#funções
def cadastrar():
    aluno = input("Digite o nome do aluno: ")
    if aluno.isalpha():
        alunos.append(aluno.upper()) #upper() força que todas as letras fiquem maiuscula
        notas = []
        for i in range(3):
            nota = float(input(f"Digite a {i+1}ª nota: ")) 
            notas.append(nota) #add nota

        notasAlunos.append(notas) #add notas do aluno a lista de notas geral de todos os alunos
    else:
        print("Era esperado um nome!")
        
def listar():
    if len(alunos)==0: #Se a lista estiver vazia mostra msg
        print("Alunos não cadastrados!")
        return
    else:
        for i in range(len(alunos)):
            print(f"{i+1}º - {alunos[i]}")
            print(f"Notas: {notasAlunos[i]}")
            # percorrendo todos vetores de notas separadamente
            for j in range(3):
                print(f"{j+1}ª nota: {notasAlunos[i][j]}")
            media = sum(notasAlunos[i]) / 3
            print(f"Sua média foi: {media:.2f}")
            if media >= 7:
                print("Situação: Aprovado")
            else:
                print("Situação: Reprovado")

def ordenar():
    if len(alunos)==0: #Se a lista estiver vazia mostra msg
        print("Alunos não cadastrados!")
        return
    else:
        alunosOrder = alunos.copy() # copia vetor alunos para novo vetor alunosOrder
        alunosOrder.sort() #ordena valores do vetor 
        for i in range(len(alunosOrder)):
            print(f"{i+1}º - {alunosOrder[i]}")

def editar():
    if len(alunos)==0: #Se a lista estiver vazia mostra msg
        print("Alunos não cadastrados!")
        return
    else:    
        listar() #chama/invoca o método listar()
        indice = int(input("Digite o núm. do aluno: "))
        print(f"Sua escolha foi: {alunos[indice-1]}")
        confirma = int(input("Deseja realmente atualizar o aluno? \n1-sim\n2-não\nDigite aqui: "))
        if confirma == 1:
            aluno = input("Digite o nome do aluno: ")
            alunos[indice-1] = aluno.upper()
        else:
            print("Atualização cancelada!")

def remover():
    if len(alunos)==0: #Se a lista estiver vazia mostra msg
        print("Alunos não cadastrados!")
        return
    else:
        listar() #chama/invoca o método listar()
        indice = int(input("Digite o núm. do aluno: "))
        print(f"Sua escolha foi: {alunos[indice-1]}")
        confirma = int(input("Deseja realmente remover este aluno? \n1-sim\n2-não\nDigite aqui: "))
        if confirma == 1:
            alunos.remove(alunos[indice-1])
        else:
            print("Remover cancelado!")

while (True): #Faz primeiro e testa depois
    print("Menu")
    print("1 - Cadastrar")
    print("2 - Editar")
    print("3 - Deletar")
    print("4 - Exibir")
    print("9 - Sair")
    try:# tratamento de erro/exceção
        op_menu = int(input("Digite a opção desejada: "))
    except ValueError:
        print("Erro: opção inválida! Tente novamente!")
        continue
    #Verifica opções do menu
    # if op_menu > 4 and op_menu < 9 or op_menu > 9 or op_menu < 1:
    #     print("Erro: opção de menu inválida! Tente novamente!")
    #     continue

    match op_menu: #em piseudocodigo seria o escolha
        case 1:
            print("Iniciar Cadastro")
            cadastrar()
        case 2:
            print("Iniciar Edição")
            editar()
        case 3:
            print("Deletar Cadastro")
            remover()
        case 4:
            print("Listar Cadastro")
            opLista = int(input("1 para listar\n2 para listar ordenado crescente\nDigite aqui: "))
            if opLista == 1:
                listar()
            elif opLista == 2:
                ordenar()
            else:
                print("Opção inválida!")
        case _:
            print("Opção inválida. Tente novamente!") #tratamento de exceção, dica do Fabiano

    if op_menu != 9: #teste de repetição do while
        continue
    else:
        print("\nApp encerrada pelo usuário!\n")
        break

