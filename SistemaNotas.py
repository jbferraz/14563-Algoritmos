#Sistema de notas escolares com menu, cadastro, edição, deleção e listar.

print("-" * 37)
print("|  .: Sistema de Notas Escolares :. |")
print("-" * 37)

alunos=[]

#funções
def cadastrar():
    aluno = input("Digite o nome do aluno: ")
    alunos.append(aluno.upper()) #upper() força que todas as letras fiquem maiusculas

def listar():
    for i in range(len(alunos)):
        print(f"{i+1}º - {alunos[i]}")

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
    if op_menu > 4 and op_menu < 9 or op_menu > 9 or op_menu < 1:
        print("Erro: opção de menu inválida! Tente novamente!")
        continue

    match op_menu: #em piseudocodigo seria o escolha
        case 1:
            print("Iniciar Cadastro")
            cadastrar()
        case 2:
            print("Iniciar Edição")
            editar()
        case 3:
            print("Deletar Cadastro")
        case 4:
            print("Listar Cadastro")
            listar()

    if op_menu != 9: #teste de repetição do while
        continue
    else:
        print("\nApp encerrada pelo usuário!\n")
        break

