#https://dontpad.com/14563

#Exercício - Controle de Estoque

# Desenvolva um programa em Python que receba o nome de um produto e armazene em uma lista 
# as quantidades vendidas nos últimos 4 meses.

# O programa deve:

# Solicitar o nome do produto.
# Receber as quantidades vendidas em cada um dos 4 meses e armazená-las em uma lista.
# Calcular a média de vendas do período.
# Receber a quantidade atual em estoque.
# Exibir o nome do produto, a média de vendas e o estoque atual.
# Classificar a situação do estoque de acordo com as regras:
# Estoque Adequado: média de vendas ≤ estoque atual.
# Estoque Baixo: média de vendas > estoque atual e estoque atual > 0.
# Produto Esgotado: estoque atual = 0.
# Apresentar a situação final do produto.

print("-" * 30)
print("|  .: Controle de Estoque :. |")
print("-" * 30)

produto = input("\nDigite o nome do produto: ")

vendas = []

for i in range(4):
    quantidade = int(input(f"Digite a quantidade vendida no mês {i + 1}: "))
    vendas.append(quantidade) #append add valor ao final do vetor

estoque_atual = int(input("Digite a quantidade atual em estoque: "))

media_vendas = sum(vendas) / len(vendas)
total_vendas = sum(vendas)
maior_venda = max(vendas)
menor_venda = min(vendas)

if estoque_atual == 0:
    situacao = "Produto Esgotado"
elif media_vendas > estoque_atual and estoque_atual > 0:
    situacao = "Estoque Baixo"
else:
    situacao = "Estoque Adequado"

print("\n--- Relatório de Estoque ---")
print(f"Produto: {produto}")
print(f"Média de vendas: {media_vendas:.2f}")
print(f"Total de vendas: {total_vendas}")
print(f"Maior venda: {maior_venda}")
print(f"Menor venda: {menor_venda}")
print(f"Estoque atual: {estoque_atual}")
print(f"Situação: {situacao}")











# if estoque_atual == 0:
#     situacao = "PRODUTO ESGOTADO"
# elif media_vendas > estoque_atual:
#     situacao = "ESTOQUE BAIXO"
# else:
#     situacao = "ESTOQUE ADEQUADO"




# print("\n--- Relatório de Estoque ---")
# print(f"Produto: {produto}")
# print(f"Média de vendas: {media_vendas:.2f}")
# print(f"Total de vendas: {total_vendas}")
# print(f"Maior venda: {maior_venda}")
# print(f"Menor venda: {menor_venda}")
# print(f"Estoque atual: {estoque}")

# print(f"Situação: {situacao}")