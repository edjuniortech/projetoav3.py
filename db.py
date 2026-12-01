import psycopg2


def criar_conexao():
    try:
        conexao = psycopg2.connect(
            host="localhost",
            database="trabalhodb",
            user="postgres",
            password="1234",
            port="5432"
        )
        return conexao
    except Exception as e:
        print(f"Erro ao conectar ao banco de dados: {e}")
        return None