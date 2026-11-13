# Exercício 6 
# Crie um programa que peça ao usuário para digitar três palavras. 
# O programa deve exibir as palavras ordenadas em ordem alfabética crescente

# palavras=[]
# # Preenche o vetor diretamente usando um laço de repetição
# for i in range(3):
#     palavra = input(f"Digite a {i + 1}ª palavra: ").strip()
#     palavras.append(palavra) #apend add valor no final do vetor
# #ordena vetor
# if palavras[1].lower() < palavras[0].lower():
#     palavra = palavras[0]
#     palavras[0] = palavras[1]
#     palavras[1] = palavra
# elif palavras[2].lower() < palavras[1].lower():
#     palavra = palavras[1]
#     palavras[1] = palavras[2]
#     palavras[2] = palavra
# elif palavras[2].lower() < palavras[0].lower():
#     palavra = palavras[0]
#     palavras[0] = palavras[2]
#     palavras[2] = palavra
# print(f"Palavras em ordem alfabética: {palavras}")

palavra1= input("Digite a 1ª palavra: ").strip().lower()
palavra2= input("Digite a 2ª palavra: ").strip().lower()
palavra3= input("Digite a 3ª palavra: ").strip().lower()
#ordena vetor
if palavra1 <= palavra2 and palavra2 <= palavra3:
    print(palavra1, palavra2, palavra3)
elif palavra1 <= palavra3 and palavra3 <= palavra2:
    print(palavra1, palavra3, palavra2)
elif palavra2 <= palavra1 and palavra1 <= palavra3:
    print(palavra2, palavra1, palavra3)
elif palavra2 <= palavra3 and palavra3 <= palavra1:
    print(palavra2, palavra3, palavra1)
elif palavra3 <= palavra1 and palavra1 <= palavra2:
    print(palavra3, palavra1, palavra2)
else:
    print(palavra3, palavra2, palavra1)

# palavras=[]
# # Preenche o vetor diretamente usando um laço de repetição
# for i in range(3):
#     palavra = input(f"Digite a {i + 1}ª palavra: ").strip()
#     palavras.append(palavra)

# # Ordena o vetor em ordem alfabética crescente
# palavras.sort(key=str.lower)

# # Exibe o vetor ordenado
# print("\nPalavras em ordem alfabética:", palavras)