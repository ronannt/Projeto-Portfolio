import mysql.connector
import pandas as pd
from pathlib import Path

try:
    arquivo = Path(__file__).parent.parent / "Excel" / "Veiculos.csv"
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
        cursor.execute("INSERT INTO veiculos (id_veiculo, modelo, valor) VALUES (%s, %s, %s);", (linha.id_veiculo, linha.modelo, int(linha.valor)))
    except Exception as erro:
        print(f"Não foi possivel inserir o veiculo {linha.id_veiculo}, na tabela. Erro:", erro)
conexao.commit()
cursor.close()
conexao.close()