import mysql.connector
import pandas as pd
from pathlib import Path


class load_parcelas:

    def __init__(self, conexao, cursor):
        self.base = Path(__file__).parent / "Excel"
        self.arquivo = self.base / "Parcelas.csv"
        self.insert_parcelas = "INSERT IGNORE INTO parcelas (id_contrato, numero_parcela, valor_parcela, data_vencimento, status_parcela) VALUES (%s, %s, %s, %s, %s);"

        try:
            self.conexao = conexao
            self.conexao.autocommit = False
            self.cursor = cursor

        except mysql.connector.Error as erro:
            print(f"Erro ao conectar no banco de dados: {erro}")
            raise

    def executar(self):
        print("Iniciando load_sql_parcelas")
        if not self.le_arquivo():
            return True
        if not self.carrega_parcelas():
            return True
        print("Finalizado load_sql_parcelas")
        print("-------------------------")
        return True
        
    def le_arquivo(self):
        try:
            self.tabela = pd.read_csv(self.arquivo)
            return True

        except Exception as erro:
            print("Erro ao ler arquivo:", erro)
            raise

    def carrega_parcelas(self):
        try:
            for linha in self.tabela.itertuples():
                self.cursor.execute(self.insert_parcelas, (int(linha.id_contrato), int(linha.numero_parcela), float(linha.valor_parcela), linha.data_vencimento, linha.status))

            self.conexao.commit()
            return True

        except mysql.connector.Error as erro:
            self.conexao.rollback()
            print(f"Erro ao inserir dados: {erro}")
            return False