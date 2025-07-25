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
