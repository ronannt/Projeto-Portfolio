import mysql.connector
import pandas as pd
from pathlib import Path

try:
    arquivo = Path(__file__).parent.parent / "Excel" / "Parcelas.csv"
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
        cursor.execute("""
            INSERT INTO parcelas (
                id_contrato,
                numero_parcela,
                valor_parcela,
                data_vencimento,
                status_parcela
            )
            VALUES (%s, %s, %s, %s, %s);
        """, (
            int(linha.id_contrato),
            int(linha.numero_parcela),
            float(linha.valor_parcela),
            linha.data_vencimento,
            linha.status
        ))

    except Exception as erro:
        print(
            f"Não foi possível inserir a parcela {linha.numero_parcela} "
            f"do contrato {linha.id_contrato}. Erro: {erro}"
        )
        exit()
conexao.commit()
cursor.close()
conexao.close()