from config.db import criar_conexao
from config.crypt import criptografar, verificar_senha


def insert_user(nome: str, email: str, senha: str):
    
    try:
        conexao = criar_conexao()
        cursor = conexao.cursor()   
        senha = criptografar(senha)
        sql = "INSERT INTO usuario (nome, email, senha) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nome, email, senha))
        conexao.commit()
        print("Usuário inserido com sucesso!")

    except Exception as e:
        conexao.rollback()
        print(f"Erro ao inserir usuário: {e}")

    finally:
        cursor.close()
        conexao.close()


def login(email: str, senha: str):
    
    try:
        conexao = criar_conexao()
        cursor = conexao.cursor()
        sql = "SELECT id_usuario, nome, email, senha FROM usuario WHERE email = %s"
        cursor.execute(sql, (email,))
        usuario = cursor.fetchone()

        if usuario and verificar_senha(senha, bytes(usuario[3])):
            print("Login bem-sucedido!")
            return usuario
        else:
            print("Email ou senha incorretos.")
            return None

    except Exception as e:
        print(f"Erro ao realizar login: {e}")
        return None

    finally:
        cursor.close()
        conexao.close()