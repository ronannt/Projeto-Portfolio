import mysql.connector
from pathlib import Path

class schema:
    def __init__(self):
        self.arquivo = Path(__file__).parent.parent / "Cria_DB" / "schema.sql"
        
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

    def executar(self):
        pass

    def ler_schema(self):
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                self.sql = f.read()
        except Exception as erro:
            print("Erro ao ler arquivo schema:", erro)
            exit()

    def executa_schema(self):
        try:
            comandos = self.sql.split(";")

            for comando in comandos:
                comando = comando.strip()
                if comando:
                    self.cursor.execute(comando)
            self.conexao.commit()
        except mysql.connector.Error as erro:
            print("Erro MySQL:", erro)
            if self.conexao:
                self.conexao.rollback()

        except Exception as erro:
            if self.conexao:
                self.conexao.rollback()
            print("Erro geral:", erro)

        finally:
            if self.cursor:
                self.cursor.close()

            if self.conexao and self.conexao.is_connected():
                self.conexao.close()
