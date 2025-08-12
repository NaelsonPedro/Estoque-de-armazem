# Lista para armazenar os produtos
armazem = []

# Loop infinito para cadastrar produtos até o usuário digitar "sair"
while True:
    produto = input('Informe o nome do produto (ou "sair" para encerrar): ')
    if produto.lower() == 'sair':
        break

    # Verificação para evitar duplicatas
    if any(item['produto'] == produto for item in armazem):
        print("Esse produto já foi cadastrado!\n")
        continue

    try:
        quantidade = int(input('Informe a quantidade: '))
        preco = float(input('Informe o preço: R$ '))
    except ValueError:
        print("Erro: Quantidade deve ser um número inteiro e preço um número decimal.\n")
        continue

    # Armazenando os dados
    item = {
        'produto': produto,
        'quantidade': quantidade,
        'preco': preco
    }
    armazem.append(item)
    print("Produto cadastrado com sucesso!\n")

# Mostrando o estoque completo
print('\nEstoque do armazém:')
for item in armazem:
    print(f"Produto: {item['produto']} | Quantidade: {item['quantidade']} | Preço: R${item['preco']:.2f}")


# Sistema de vendas
while True:
    print("\nDigite o nome do produto para comprar (ou 'sair' para encerrar):")
    nome = input('Produto: ')
    if nome.lower() == 'sair':
        break


    # Procurar o produto no armazém
    encontrado = None
    for item in armazem:
        if item['produto'] == nome:
            encontrado = item
            break


    if not encontrado:
        print("Produto não encontrado no estoque.")
        continue

    try:
        qtd_venda = int(input("Quantidade desejada: "))
    except ValueError:
        print("Quantidade inválida.")
        continue

    if qtd_venda > encontrado['quantidade']:
        print("Quantidade insuficiente no estoque.")
    else:
        total = qtd_venda * encontrado['preco']
        encontrado['quantidade'] -= qtd_venda
        print(f"Compra realizada com sucesso! Total: R${total:.2f}")


# Estoque final
print("\nEstoque final:")
for item in armazem:
    print(f"{item['produto']} - {item['quantidade']} unidades restante - R${item['preco']:.2f}")