import mysql.connector
import pandas as pd
from pathlib import Path

try:
    arquivo = Path(__file__).parent.parent / "Excel" / "Contratos.csv"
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
        cursor.execute("""INSERT INTO contratos (id_cliente, id_veiculo, valor_entrada, valor_financiado, taxa_juros, numero_parcelas, valor_parcela)VALUES (%s, %s, %s, %s, %s, %s, %s);""", 
                       (linha.id_cliente, linha.id_veiculo, float(linha.valor_entrada), float(linha.valor_financiado), float(linha.taxa_juros), int(linha.numero_parcelas), float(linha.valor_parcela)))
        
    except Exception as erro:
        print(f"Não foi possivel inserir o veiculo {linha.id_veiculo}, na tabela. Erro:", erro)
conexao.commit()
cursor.close()
conexao.close()