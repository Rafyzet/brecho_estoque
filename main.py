
import json
import os

ARQUIVO = "estoque.json"


# =========================
# FUNÇÕES AUXILIARES
# =========================

def carregar_estoque():
    if not os.path.exists(ARQUIVO):
        return []

    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_estoque(estoque):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(estoque, f, indent=4, ensure_ascii=False)


# =========================
# CADASTRAR PRODUTO
# =========================

def cadastrar_produto(estoque):
    nome = input("Nome do produto: ")
    categoria = input("Categoria: ")
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço: "))

    produto = {
        "id": len(estoque) + 1,
        "nome": nome,
        "categoria": categoria,
        "quantidade": quantidade,
        "preco": preco
    }

    estoque.append(produto)
    salvar_estoque(estoque)

    print("\nProduto cadastrado com sucesso!\n")


# =========================
# LISTAR PRODUTOS
# =========================

def listar_produtos(estoque):
    if not estoque:
        print("\nNenhum produto cadastrado.\n")
        return

    print("\n===== ESTOQUE =====")

    for produto in estoque:
        print(f"""
ID: {produto['id']}
Nome: {produto['nome']}
Categoria: {produto['categoria']}
Quantidade: {produto['quantidade']}
Preço: R$ {produto['preco']:.2f}
-----------------------------
""")


# =========================
# ENTRADA DE MERCADORIA
# =========================

def entrada_mercadoria(estoque):
    listar_produtos(estoque)

    id_produto = int(input("Digite o ID do produto: "))

    for produto in estoque:
        if produto["id"] == id_produto:
            quantidade = int(input("Quantidade de entrada: "))
            produto["quantidade"] += quantidade

            salvar_estoque(estoque)

            print("\nEntrada registrada com sucesso!\n")
            return

    print("\nProduto não encontrado.\n")


# =========================
# SAÍDA DE MERCADORIA
# =========================

def saida_mercadoria(estoque):
    listar_produtos(estoque)

    id_produto = int(input("Digite o ID do produto: "))

    for produto in estoque:
        if produto["id"] == id_produto:

            quantidade = int(input("Quantidade de saída: "))

            if quantidade > produto["quantidade"]:
                print("\nEstoque insuficiente.\n")
                return

            produto["quantidade"] -= quantidade

            salvar_estoque(estoque)

            print("\nSaída registrada com sucesso!\n")
            return

    print("\nProduto não encontrado.\n")


# =========================
# MENU
# =========================

def menu():
    estoque = carregar_estoque()

    while True:
        print("""
========= BRECHÓ =========

1 - Cadastrar Produto
2 - Listar Produtos
3 - Entrada de Mercadoria
4 - Saída de Mercadoria
5 - Sair

==========================
""")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto(estoque)

        elif opcao == "2":
            listar_produtos(estoque)

        elif opcao == "3":
            entrada_mercadoria(estoque)

        elif opcao == "4":
            saida_mercadoria(estoque)

        elif opcao == "5":
            print("\nSistema encerrado.")
            break

        else:
            print("\nOpção inválida.\n")


# EXECUTA O PROGRAMA
menu()
