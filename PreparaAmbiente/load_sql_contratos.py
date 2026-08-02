import mysql.connector
import pandas as pd
from pathlib import Path


class load_contratos:

    def __init__(self):
        self.base = Path(__file__).parent / "Excel"
        self.arquivo = self.base / "Contratos.csv"
        self.insert_contratos = "INSERT IGNORE INTO contratos (id_cliente, id_veiculo, valor_entrada, valor_financiado, taxa_juros, numero_parcelas, valor_parcela)VALUES (%s, %s, %s, %s, %s, %s, %s);"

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
        print("Iniciando load_sql_contratos")
        if not self.le_arquivo():
            return True
        if not self.carrega_contratos():
            return True
        if not self.fecha_conexao():
            return True
        print("Finalizado load_sql_contratos")
        print("-------------------------")
        return True
        
    def le_arquivo(self):
        try:
            self.tabela = pd.read_csv(self.arquivo)
            return True

        except Exception as erro:
            print("Erro ao ler arquivo:", erro)
            return False

    def carrega_contratos(self):
        try:
            for linha in self.tabela.itertuples():
                self.cursor.execute(self.insert_contratos, (linha.id_cliente, linha.id_veiculo, float(linha.valor_entrada), float(linha.valor_financiado), float(linha.taxa_juros), int(linha.numero_parcelas), float(linha.valor_parcela)))

            self.conexao.commit()
            return True

        except mysql.connector.Error as erro:
            self.conexao.rollback()
            print(f"Erro ao inserir contratos: {erro}")
            return False

if __name__ == "__main__":

    try:
        print("Iniciando processamento")
        test = load_contratos()
        test.executar()

    except Exception as erro:
        print(f"Erro crítico processamento: {erro}")