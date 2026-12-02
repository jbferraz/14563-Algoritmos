print("-" * 36)
print("| Exercicios de Laços de Repetição |")
print("-" * 36)

print("\nLaço For/Para\n")
for i in range(10):
    print(f"{i + 1}ª volta!")

print("\nLaços de repetição condicionais\n")
print("- Laço While/Enquanto -")
op1 = 0
while op1 == 0: #este laço primeiro testa, depois faz
    print("Para saltar para o do while digite 1 ou 0 para continuar")
    op1 = int(input("Digite 0 ou 1: "))

print("\n- Laço Do While/Enquanto -")
while True: #esta laço primeiro faz, depois testa
    print("Para encerrar o exercicio digite 1 ou 0 para continuar")
    op2 = int(input("Digite 0 ou 1: "))
    if op2 == 0:
        continue
    else:
        print("\nExercicio de Laços encerrado pelo user!")
        break


