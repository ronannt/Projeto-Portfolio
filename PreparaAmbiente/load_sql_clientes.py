import mysql.connector
import pandas as pd
from pathlib import Path


class load_clientes:

    def __init__(self):
        self.base = Path(__file__).parent / "Excel"
        self.arquivo = self.base / "Clientes.csv"
        self.insert_clientes = "INSERT INTO clientes (id_cliente, nome, cpf) VALUES (%s, %s, %s);"

        try:
            self.conexao = mysql.connector.connect(
                host='localhost', 
                user='root',
                password='Password@123',
                database='db_portfolio')
            self.conexao.autocommit = False
            self.cursor = self.conexao.cursor()

        except mysql.connector.Error as erro:
            print(f"Erro ao conectar no banco de dados: {erro}")
            raise

    def fecha_conexao(self):
        try:
            self.cursor.close()
            self.conexao.close()
            print("Conexão fechada com sucesso.")
            return True
            
        except mysql.connector.Error as erro:
            print(f"Erro ao fechar conexao: {erro}")
            return False

    def executar(self):
        if not self.le_arquivo():
            return
        if not self.carrega_clientes():
            return
        if not self.fecha_conexao():
            return
        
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