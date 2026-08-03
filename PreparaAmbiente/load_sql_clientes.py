import mysql.connector
import pandas as pd
from pathlib import Path


class load_clientes:
    def __init__(self, conexao, cursor):
        self.base = Path(__file__).parent / "Excel"
        self.arquivo = self.base / "Clientes.csv"
        self.insert_clientes = "INSERT IGNORE INTO clientes (id_cliente, nome, cpf) VALUES (%s, %s, %s);"

        try:
            self.conexao = conexao
            self.conexao.autocommit = False
            self.cursor = cursor

        except mysql.connector.Error as erro:
            print(f"Erro ao conectar no banco de dados: {erro}")
            raise

    def executar(self):
        print("Iniciando load_sql_clientes")
        if not self.le_arquivo():
            return True
        if not self.carrega_clientes():
            return True
        print("Finalizando load_sql_clientes")
        print("-------------------------")
        return True
        
    def le_arquivo(self):
        try:
            self.tabela = pd.read_csv(self.arquivo)
            return True

        except Exception as erro:
            print("Erro ao ler arquivo:", erro)
            raise

    def carrega_clientes(self):
        try:
            for linha in self.tabela.itertuples():
                self.cursor.execute(self.insert_clientes, (linha.id_cliente, linha.Nome, int(linha.CPF)))                 

            self.conexao.commit()
            return True

        except mysql.connector.Error as erro:
            print(f"Erro ao inserir dados: {erro}")
            self.conexao.rollback()
            return False