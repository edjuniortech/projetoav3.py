from config.db import criar_conexao


# ======================= CLIENTE =======================
def create_cliente(user_id, nome, cpf, email, telefone):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    try:
        sql = 'INSERT INTO cliente (nome, cpf, email, telefone, id_usuario) VALUES (%s, %s, %s, %s, %s)'
        cursor.execute(sql, (nome, cpf, email, telefone or None, user_id))
        conexao.commit()
        print("Cliente criado com sucesso!")
    except Exception as e:
        conexao.rollback()
        print(f"Erro ao criar cliente: {e}")
    finally:
        cursor.close()
        conexao.close()


def list_cliente(user_id):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    sql = 'SELECT * FROM cliente WHERE id_usuario = %s ORDER BY cod_cliente'
    cursor.execute(sql, (user_id,))
    clientes = cursor.fetchall()
    cursor.close()
    conexao.close()

    if clientes:
        print("\nLista de clientes:")
        for c in clientes:
            print(f"ID: {c[0]}, Nome: {c[1]}, CPF: {c[2]}, Email: {c[3]}, Telefone: {c[4]}")
    else:
        print("Nenhum cliente encontrado.")


def delet_cliente(user_id, cod_cliente):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    try:
        sql = 'DELETE FROM cliente WHERE cod_cliente = %s AND id_usuario = %s'
        cursor.execute(sql, (cod_cliente, user_id))
        conexao.commit()
        if cursor.rowcount == 0:
            print("Cliente não encontrado.")
        else:
            print("Cliente deletado com sucesso!")
    except Exception as e:
        conexao.rollback()
        print(f"Erro ao deletar cliente (ele pode ter vendas): {e}")
    finally:
        cursor.close()
        conexao.close()


# ====================== FUNCIONARIO ======================
def create_funcionario(user_id, nome, cargo, data_admissao):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    try:
        sql = 'INSERT INTO funcionario (nome, cargo, data_admissao, id_usuario) VALUES (%s, %s, %s, %s)'
        cursor.execute(sql, (nome, cargo, data_admissao or None, user_id))
        conexao.commit()
        print("Funcionário criado com sucesso!")
    except Exception as e:
        conexao.rollback()
        print(f"Erro ao criar funcionário: {e}")
    finally:
        cursor.close()
        conexao.close()


def list_funcionario(user_id):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    sql = 'SELECT * FROM funcionario WHERE id_usuario = %s ORDER BY cod_funcionario'
    cursor.execute(sql, (user_id,))
    funcionarios = cursor.fetchall()
    cursor.close()
    conexao.close()

    if funcionarios:
        print("\nLista de funcionários:")
        for f in funcionarios:
            print(f"ID: {f[0]}, Nome: {f[1]}, Cargo: {f[2]}, Admissão: {f[3]}")
    else:
        print("Nenhum funcionário encontrado.")


def delet_funcionario(user_id, cod_funcionario):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    try:
        sql = 'DELETE FROM funcionario WHERE cod_funcionario = %s AND id_usuario = %s'
        cursor.execute(sql, (cod_funcionario, user_id))
        conexao.commit()
        if cursor.rowcount == 0:
            print("Funcionário não encontrado.")
        else:
            print("Funcionário deletado com sucesso!")
    except Exception as e:
        conexao.rollback()
        print(f"Erro ao deletar funcionário (ele pode ter vendas): {e}")
    finally:
        cursor.close()
        conexao.close()


# ======================== PRODUTO ========================
def create_produto(user_id, nome_produto, descricao, preco_atual, estoque):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    try:
        sql = 'INSERT INTO produto (nome_produto, descricao, preco_atual, estoque, id_usuario) VALUES (%s, %s, %s, %s, %s)'
        cursor.execute(sql, (nome_produto, descricao or None, preco_atual, estoque, user_id))
        conexao.commit()
        print("Produto criado com sucesso!")
    except Exception as e:
        conexao.rollback()
        print(f"Erro ao criar produto: {e}")
    finally:
        cursor.close()
        conexao.close()


def list_produto(user_id):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    sql = 'SELECT * FROM produto WHERE id_usuario = %s ORDER BY cod_produto'
    cursor.execute(sql, (user_id,))
    produtos = cursor.fetchall()
    cursor.close()
    conexao.close()

    if produtos:
        print("\nLista de produtos:")
        for p in produtos:
            print(f"ID: {p[0]}, Produto: {p[1]}, Descrição: {p[2]}, Preço: R$ {p[3]}, Estoque: {p[4]}")
    else:
        print("Nenhum produto encontrado.")


def delet_produto(user_id, cod_produto):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    try:
        sql = 'DELETE FROM produto WHERE cod_produto = %s AND id_usuario = %s'
        cursor.execute(sql, (cod_produto, user_id))
        conexao.commit()
        if cursor.rowcount == 0:
            print("Produto não encontrado.")
        else:
            print("Produto deletado com sucesso!")
    except Exception as e:
        conexao.rollback()
        print(f"Erro ao deletar produto (ele pode estar em vendas): {e}")
    finally:
        cursor.close()
        conexao.close()


# ========================= VENDA =========================
def create_venda(user_id, cod_cliente, cod_funcionario):
    """Cria a venda com valor_total 0 e devolve o número dela."""
    conexao = criar_conexao()
    cursor = conexao.cursor()
    try:
        sql = '''INSERT INTO venda (cod_cliente, cod_funcionario, data, horario, valor_total, id_usuario)
                 VALUES (%s, %s, CURRENT_DATE, CURRENT_TIME, 0, %s) RETURNING num_venda'''
        cursor.execute(sql, (cod_cliente, cod_funcionario, user_id))
        num_venda = cursor.fetchone()[0]
        conexao.commit()
        print(f"Venda nº {num_venda} criada com sucesso!")
        return num_venda
    except Exception as e:
        conexao.rollback()
        print(f"Erro ao criar venda (confira o ID do cliente e do funcionário): {e}")
        return None
    finally:
        cursor.close()
        conexao.close()


def create_item(user_id, num_venda, cod_produto, quantidade):
    """Adiciona o produto na venda, tira do estoque e soma no valor_total."""
    conexao = criar_conexao()
    cursor = conexao.cursor()
    try:
        cursor.execute('SELECT preco_atual, estoque FROM produto WHERE cod_produto = %s AND id_usuario = %s',
                       (cod_produto, user_id))
        produto = cursor.fetchone()
        if produto is None:
            print("Produto não encontrado.")
            return

        preco, estoque = produto
        if quantidade > estoque:
            print(f"Estoque insuficiente! Disponível: {estoque}")
            return

        cursor.execute('UPDATE venda SET valor_total = valor_total + %s WHERE num_venda = %s AND id_usuario = %s',
                       (preco * quantidade, num_venda, user_id))
        if cursor.rowcount == 0:
            conexao.rollback()
            print("Venda não encontrada.")
            return

        cursor.execute('''INSERT INTO item_venda (num_venda, cod_produto, quantidade_comprada, preco_venda, id_usuario)
                          VALUES (%s, %s, %s, %s, %s)''',
                       (num_venda, cod_produto, quantidade, preco, user_id))
        cursor.execute('UPDATE produto SET estoque = estoque - %s WHERE cod_produto = %s',
                       (quantidade, cod_produto))
        conexao.commit()
        print("Item adicionado com sucesso!")
    except Exception as e:
        conexao.rollback()
        print(f"Erro ao adicionar item (esse produto já está na venda?): {e}")
    finally:
        cursor.close()
        conexao.close()


def list_venda(user_id):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    sql = '''SELECT venda.num_venda, cliente.nome, funcionario.nome, venda.data, venda.horario, venda.valor_total
             FROM venda
             INNER JOIN cliente ON venda.cod_cliente = cliente.cod_cliente
             INNER JOIN funcionario ON venda.cod_funcionario = funcionario.cod_funcionario
             WHERE venda.id_usuario = %s
             ORDER BY venda.num_venda'''
    cursor.execute(sql, (user_id,))
    vendas = cursor.fetchall()
    cursor.close()
    conexao.close()

    if vendas:
        print("\nLista de vendas:")
        for v in vendas:
            print(f"Venda: {v[0]}, Cliente: {v[1]}, Funcionário: {v[2]}, Data: {v[3]}, Hora: {v[4]}, Total: R$ {v[5]}")
    else:
        print("Nenhuma venda encontrada.")


def list_item(user_id, num_venda):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    sql = '''SELECT produto.nome_produto, item_venda.quantidade_comprada, item_venda.preco_venda
             FROM item_venda
             INNER JOIN produto ON item_venda.cod_produto = produto.cod_produto
             WHERE item_venda.num_venda = %s AND item_venda.id_usuario = %s'''
    cursor.execute(sql, (num_venda, user_id))
    itens = cursor.fetchall()
    cursor.close()
    conexao.close()

    if itens:
        print(f"\nItens da venda {num_venda}:")
        for i in itens:
            print(f"Produto: {i[0]}, Quantidade: {i[1]}, Preço: R$ {i[2]}")
    else:
        print("Nenhum item encontrado para essa venda.")


# ======================= RELATÓRIOS =======================
def relatorio_inner_join(user_id):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    sql = '''SELECT
                venda.num_venda,
                cliente.nome AS nome_cliente,
                funcionario.nome AS nome_funcionario,
                venda.data,
                venda.valor_total
             FROM venda
             INNER JOIN cliente
                ON venda.cod_cliente = cliente.cod_cliente
             INNER JOIN funcionario
                ON venda.cod_funcionario = funcionario.cod_funcionario
             WHERE venda.id_usuario = %s'''
    cursor.execute(sql, (user_id,))
    linhas = cursor.fetchall()
    cursor.close()
    conexao.close()

    print("\nINNER JOIN - Vendas com cliente e funcionário:")
    for l in linhas:
        print(f"Venda: {l[0]}, Cliente: {l[1]}, Funcionário: {l[2]}, Data: {l[3]}, Total: R$ {l[4]}")
    if not linhas:
        print("Nenhum resultado.")


def relatorio_left_join(user_id):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    sql = '''SELECT
                cliente.cod_cliente,
                cliente.nome AS nome_cliente,
                venda.num_venda,
                venda.data,
                venda.valor_total
             FROM cliente
             LEFT JOIN venda
                ON cliente.cod_cliente = venda.cod_cliente
             WHERE cliente.id_usuario = %s'''
    cursor.execute(sql, (user_id,))
    linhas = cursor.fetchall()
    cursor.close()
    conexao.close()

    print("\nLEFT JOIN - Clientes e suas vendas (inclui quem nunca comprou):")
    for l in linhas:
        print(f"Cliente: {l[0]} - {l[1]}, Venda: {l[2]}, Data: {l[3]}, Total: {l[4]}")
    if not linhas:
        print("Nenhum resultado.")


def relatorio_right_join(user_id):
    conexao = criar_conexao()
    cursor = conexao.cursor()
    sql = '''SELECT
                produto.cod_produto,
                produto.nome_produto,
                produto.preco_atual,
                item_venda.num_venda,
                item_venda.quantidade_comprada
             FROM item_venda
             RIGHT JOIN produto
                ON item_venda.cod_produto = produto.cod_produto
             WHERE produto.id_usuario = %s'''
    cursor.execute(sql, (user_id,))
    linhas = cursor.fetchall()
    cursor.close()
    conexao.close()

    print("\nRIGHT JOIN - Produtos e vendas (inclui produtos nunca vendidos):")
    for l in linhas:
        print(f"Produto: {l[0]} - {l[1]}, Preço: R$ {l[2]}, Venda: {l[3]}, Quantidade: {l[4]}")
    if not linhas:
        print("Nenhum resultado.")