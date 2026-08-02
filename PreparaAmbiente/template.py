import mysql.connector
from pathlib import Path


class template:

    def __init__(self):
        self.base = Path(__file__).parent / "Excel"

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
        if not self.fecha_conexao():
            return

if __name__ == "__main__":

    try:
        print("Iniciando processamento")
        test = template()
        test.executar()

    except Exception as erro:
        print(f"Erro crítico processamento: {erro}")