#01 Criar novo arquivo exercLacoPara.py
#Criar algoritmo que leia 3 nomes e imprima todos após a leitura

# exercLacoPara.py

nomes = []

for i in range(3):
    nome = input(f"Digite o {i + 1}º nome: ")
    nomes.append(nome)

print("\nNomes informados:")

for nome in nomes:
    print(nome)

#02 Criar novo arquivo exercLacoWhile.py
#Criar algoritmo que leia um numero inteiro, enquanto este 
# numero == impar leia novamente e só encerra quando o numero for Par.

# exercLacoWhile.py

numero = int(input("Digite um número inteiro: "))

while numero % 2 != 0:
    print("Número ímpar! Digite novamente.")
    numero = int(input("Digite um número inteiro: "))

print("Número par informado. Programa encerrado.")

#03 Criar novo arquivo exercLacoDoWhile.py
#Criar algoritmo que leia uma senha, enquanto a senha for != "SenacTech"
# leia novamente a senha, quando acertar exibe msg que acertou a senha.

# exercLacoDoWhile.py

while True:
    senha = input("Digite a senha: ")

    if senha == "SenacTech":
        print("Parabéns! Você acertou a senha.")
        break
    print("Senha incorreta. Tente novamente.")


#04 - exercLacoPara2.py
# Enunciado

#Crie um algoritmo que leia o nome e a nota de 5 alunos. Ao final, exiba:

# Nome e nota de cada aluno.
# A média da turma.
# Quantos alunos tiveram nota maior ou igual a 7.

# exercLacoPara2.py

nomes = []
notas = []
soma = 0
aprovados = 0

for i in range(5):
    nome = input(f"Digite o nome do {i + 1}º aluno: ")
    nota = float(input("Digite a nota: "))

    nomes.append(nome)
    notas.append(nota)

    soma += nota

    if nota >= 7:
        aprovados += 1

media = soma / 5

print("\nRelatório da Turma")

for i in range(5):
    print(f"{nomes[i]} - Nota: {notas[i]}")

print(f"\nMédia da turma: {media:.2f}")
print(f"Alunos aprovados: {aprovados}")


#05 - exercLacoWhile2.py
# Enunciado
# Crie um algoritmo que solicite um número inteiro positivo ao usuário.
# Enquanto o usuário informar um número negativo, o sistema deve solicitar novamente.
# Quando um número positivo for informado, exiba sua tabuada de 1 a 10.
# exercLacoWhile2.py

numero = int(input("Digite um número positivo: "))

while numero < 0:
    print("Número inválido!")
    numero = int(input("Digite um número positivo: "))

print(f"\nTabuada do {numero}")

contador = 1

while contador <= 10:
    print(f"{numero} x {contador} = {numero * contador}")
    contador += 1


#06 - exercLacoDoWhile2.py
# Enunciado
# Crie um algoritmo que solicite usuário e senha.
# O sistema só permitirá acesso quando:
# Usuário = "admin"
# Senha = "1234"
# Enquanto algum dos dados estiver incorreto, solicite novamente.
# Ao acertar, exiba a mensagem:
# "Login realizado com sucesso!"
# exercLacoDoWhile2.py

while True:
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario == "admin" and senha == "1234":
        print("Login realizado com sucesso!")
        break

    print("Usuário ou senha incorretos. Tente novamente.\n")

