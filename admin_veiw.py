from servisos.padaria_servicos import (
    create_cliente, list_cliente, delet_cliente,
    create_funcionario, list_funcionario, delet_funcionario,
    create_produto, list_produto, delet_produto,
    create_venda, create_item, list_venda, list_item,
    relatorio_inner_join, relatorio_left_join, relatorio_right_join
)


# ======================= CLIENTES =======================
def menu_clientes(user_id):
    while True:
        print("\n======= CLIENTES =======")
        print("1. Criar cliente")
        print("2. Listar clientes")
        print("3. Deletar cliente")
        print("0. Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome: ")
            cpf = input("Digite o CPF (11 números): ")
            email = input("Digite o email: ")
            telefone = input("Digite o telefone: ")
            create_cliente(user_id, nome, cpf, email, telefone)
        elif opcao == "2":
            list_cliente(user_id)
        elif opcao == "3":
            cod = input("Digite o ID do cliente a ser deletado: ")
            delet_cliente(user_id, cod)
        elif opcao == "0":
            break
        else:
            print("Opção inválida. Tente novamente.")


# ====================== FUNCIONÁRIOS ======================
def menu_funcionarios(user_id):
    while True:
        print("\n===== FUNCIONÁRIOS =====")
        print("1. Criar funcionário")
        print("2. Listar funcionários")
        print("3. Deletar funcionário")
        print("0. Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome: ")
            cargo = input("Digite o cargo: ")
            data = input("Data de admissão (AAAA-MM-DD): ")
            create_funcionario(user_id, nome, cargo, data)
        elif opcao == "2":
            list_funcionario(user_id)
        elif opcao == "3":
            cod = input("Digite o ID do funcionário a ser deletado: ")
            delet_funcionario(user_id, cod)
        elif opcao == "0":
            break
        else:
            print("Opção inválida. Tente novamente.")


# ======================== PRODUTOS ========================
def menu_produtos(user_id):
    while True:
        print("\n======= PRODUTOS =======")
        print("1. Criar produto")
        print("2. Listar produtos")
        print("3. Deletar produto")
        print("0. Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome do produto: ")
            descricao = input("Digite a descrição: ")
            preco = input("Digite o preço (ex: 12.50): ").replace(",", ".")
            estoque = input("Digite o estoque: ")
            create_produto(user_id, nome, descricao, preco, estoque)
        elif opcao == "2":
            list_produto(user_id)
        elif opcao == "3":
            cod = input("Digite o ID do produto a ser deletado: ")
            delet_produto(user_id, cod)
        elif opcao == "0":
            break
        else:
            print("Opção inválida. Tente novamente.")


# ========================= VENDAS =========================
def nova_venda(user_id):
    list_cliente(user_id)
    cod_cliente = input("Digite o ID do cliente: ")
    list_funcionario(user_id)
    cod_funcionario = input("Digite o ID do funcionário: ")
    num_venda = create_venda(user_id, cod_cliente, cod_funcionario)

    if num_venda:
        list_produto(user_id)
        while True:
            cod_produto = input("ID do produto (ou Enter para finalizar): ")
            if cod_produto == "":
                break
            quantidade = input("Quantidade: ")
            if quantidade.isdigit():
                create_item(user_id, num_venda, cod_produto, int(quantidade))
            else:
                print("Quantidade inválida.")


def menu_vendas(user_id):
    while True:
        print("\n======== VENDAS ========")
        print("1. Nova venda")
        print("2. Listar vendas")
        print("3. Listar itens de uma venda")
        print("0. Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nova_venda(user_id)
        elif opcao == "2":
            list_venda(user_id)
        elif opcao == "3":
            num_venda = input("Digite o número da venda: ")
            if num_venda.isdigit():
                list_item(user_id, num_venda)
            else:
                print("Número de venda inválido.")
        elif opcao == "0":
            break
        else:
            print("Opção inválida. Tente novamente.")


# ======================= RELATÓRIOS =======================
def menu_relatorios(user_id):
    while True:
        print("\n====== RELATÓRIOS (JOINs) ======")
        print("1. INNER JOIN - Vendas com cliente e funcionário")
        print("2. LEFT JOIN  - Clientes e suas vendas")
        print("3. RIGHT JOIN - Produtos e itens vendidos")
        print("0. Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            relatorio_inner_join(user_id)
        elif opcao == "2":
            relatorio_left_join(user_id)
        elif opcao == "3":
            relatorio_right_join(user_id)
        elif opcao == "0":
            break
        else:
            print("Opção inválida. Tente novamente.")


# ========================== PAINEL ==========================
def panel(user_authenticated):
    if user_authenticated:
        user_id = user_authenticated[0]
        while True:
            print(f"\nBem-vindo ao painel da padaria! {user_authenticated[1]}")
            print("\n======= PAINEL PÃO QUENTINHO =======")
            print("1. Clientes")
            print("2. Funcionários")
            print("3. Produtos")
            print("4. Vendas")
            print("5. Relatórios (JOINs)")
            print("0. Sair")
            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                menu_clientes(user_id)
            elif opcao == "2":
                menu_funcionarios(user_id)
            elif opcao == "3":
                menu_produtos(user_id)
            elif opcao == "4":
                menu_vendas(user_id)
            elif opcao == "5":
                menu_relatorios(user_id)
            elif opcao == "0":
                print("Saindo do painel...")
                break
            else:
                print("Opção inválida. Tente novamente.")
    else:
        print("Acesso negado. Faça login para acessar o painel.")