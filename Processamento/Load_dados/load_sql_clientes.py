import mysql.connector
import pandas as pd
from pathlib import Path

try:
    arquivo = Path(__file__).parent.parent / "Excel" / "Clientes.csv"
    tabela = pd.read_csv(arquivo)
except Exception as erro:
    print("Erro ao ler arquivo:", erro)
    exit()

try:
    conexao = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Password@123',
        database='db_portfolio'
    )
    cursor = conexao.cursor()
except Exception as erro:
    print("Erro ao conectar:", erro)
    exit()

for linha in tabela.itertuples():
    try:
        cursor.execute("INSERT INTO clientes (id_cliente, nome, cpf) VALUES (%s, %s, %s);", (linha.id_cliente, linha.Nome, int(linha.CPF)))
    except Exception as erro:
        print(f"Não foi possivel inserir o cliente {linha.id_cliente}, na tabela. Erro:", erro)
conexao.commit()
cursor.close()
conexao.close()