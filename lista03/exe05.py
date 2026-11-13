#Exercício 5 
# Crie um programa que peça ao usuário para digitar duas palavras (strings) e compare-as 
# em ordem alfabética. Exiba qual palavra vem primeiro na ordem alfabética.
palavra1 = input("Digite a 1ª palavra: ").strip() 
#posso usar função strip() para tirar possiveis espaços
palavra2 = input("Digite a 2ª palavra: ").strip()
if palavra1.lower() < palavra2.lower(): # verifica se valores são iguais
    #posso usar a função lower() para converter para minusculo
    print(f"A palavra '{palavra1}' vem primeiro na ordem alfabética.")
elif palavra2.lower() < palavra1.lower():
    print(f"A palavra '{palavra2}' vem primeiro na ordem alfabética.")
else:
    print("As duas palavras são iguais na ordem alfabética.")
