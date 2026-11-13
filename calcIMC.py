print(".: Calculadora de IMC :.")
nome=input("Digite seu nome: ")
altura=float(input("Digite sua altura: "))
peso=float(input("Digite seu peso: "))
imc=peso/(altura**2)
#print(nome, "seu IMC é de: ",f"{imc:.2f}") # formata decimal com f-string

if imc<18.5:
    resultado="abaixo do peso"
elif imc<24.9:
    resultado="peso ideal"
elif imc<29.9:
    resultado="sobrepeso"
elif imc<34.9:
    resultado="obesidade grau I"
elif imc<39.9:
    resultado="obesidade grau II"
else:
    resultado="obesidade grau III"

print(nome, 
      "seu IMC é de: ",
      round(imc,2), 
      "e você esta com: ",
      resultado) # formata usando função round(valor, num. de casas decimais)
