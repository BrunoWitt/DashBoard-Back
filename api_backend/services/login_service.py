import bcrypt
from jose import jwt
from datetime import datetime, timedelta

from dataBase.dataBase import connect_db, close_db


def validarLogin(email: str, password_string: str):
    """Função responsável por validar a senha digitada pelo usuário com a armazenada no database

    Args:
        email (str): Email inserido pelo usuário
        password_string (str): Senha inserida pelo usuário que será comparada com a senha hash do DB

    Returns: Retorna o cargo e id do usuário para salvamento nos cookies(para permitir ir para outras pages)
    """
    
    connection = connect_db()
    cursor = connection.cursor()
    
    query = "SELECT password_hash, role, id FROM users WHERE email = %s"
    cursor.execute(query, (email, ))
    
    resultado = cursor.fetchone()
    close_db(connection)
    
    if resultado is None:
        return None, None
    
    hash_armazenado_str, role, id = resultado
    
    try:
        senha_correta = bcrypt.checkpw(
            password_string.encode('utf-8'),
            hash_armazenado_str.encode('utf-8')
        )
    except ValueError as e:
        return None, None
    
    if senha_correta:
        return role, id
    
    else:
        return None, None


def tokenLogin(id: int, role: str):
    """Função responsável por fazer o token de acesso para o frontend

    Args:
        id (int): Id do usuário
        role (str): Permissões que o usuário terá no site

    Returns:
        token: retorna o token
    """
    SECRET_KEY = "123"
    
    payload = {
        "sub": str(id),
        "role": role,
    }
    
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")