# Exercício 4 
# Crie um programa que peça ao usuário para digitar duas palavras. O programa deve 
# comparar o comprimento das duas palavras e dizer qual delas tem mais caracteres ou se 
# elas têm o mesmo número de caracteres.
palavra1 = input("Digite a 1ª palavra: ").strip() 
#posso usar função strip() para tirar possiveis espaços
palavra2 = input("Digite a 2ª palavra: ").strip()
if len(palavra1) > len(palavra2): # verifica num caracter
    print(f"A palavra '{palavra1}' é maior em caracteres.")
elif len(palavra2) > len(palavra1):
    print(f"A palavra '{palavra2}'  é menor em caracteres.")
else:
    print("As duas palavras são iguais em núm. de caracteres.")
