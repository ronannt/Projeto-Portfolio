import mysql.connector
from pathlib import Path


arquivo = Path(__file__).parent.parent / "Python" / "schema.sql"

# Conexão
try:
    conexao = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Password@123'
    )
    cursor = conexao.cursor()

except Exception as erro:
    print("Erro ao conectar:", erro)
    exit()

# Ler arquivo schema
try:
    with open(arquivo, "r", encoding="utf-8") as f:
        sql = f.read()
except Exception as erro:
    print("Erro ao ler arquivo schema:", erro)
    exit()

# Executa schema
try:
    comandos = sql.split(";")

    for comando in comandos:
        comando = comando.strip()
        if comando:
            cursor.execute(comando)
    conexao.commit()

except mysql.connector.Error as erro:
    print("Erro MySQL:", erro)
    if conexao:
        conexao.rollback()

except Exception as erro:
    if conexao:
        conexao.rollback()
    print("Erro geral:", erro)

finally:
    if cursor:
        cursor.close()

    if conexao and conexao.is_connected():
        conexao.close()
