import psycopg2

def connect_db():
    """Função responsável por conectar no banco de dados

    Returns: retorna a conexão
    """
    
    connect = psycopg2.connect(
        user = 'postgres',
        password = '123',
        host = 'localhost',
        port = '5432',
        database = 'dashBoard'
    )
    
    return connect

def close_db(connection):
    """Função responsável por encerrar conexão com banco de dados"""
    connection.close()