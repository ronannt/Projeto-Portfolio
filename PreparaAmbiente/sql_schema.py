import mysql.connector
from pathlib import Path

class schema:
    def __init__(self):
        self.arquivo = Path(__file__).parent / "schema.sql"
        
        try:
            self.conexao = mysql.connector.connect(
                host='localhost', 
                user='root',
                password='Password@123')
            self.conexao.autocommit = False
            self.cursor = self.conexao.cursor()

        except mysql.connector.Error as erro:
            print(f"Erro ao conectar no banco de dados: {erro}")
            raise

    def executar(self):
        print("Iniciando schema_sql")
        if not self.ler_schema():
            return
        if not self.executa_schema():
            return
        print("Finalizado schema_sql")
        print("-------------------------")
        self.fecha_conexao()
        return True

    def fecha_conexao(self):
          try:
            self.cursor.close()
            self.conexao.close()
            return True
          
          except mysql.connector.Error as erro:
            print(f"Erro ao fechar conexao: {erro}")
            return False

    def ler_schema(self):
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                self.sql = f.read()
                return True
        except Exception as erro:
            print("Erro ao ler arquivo schema:", erro)
            return False

    def executa_schema(self):
        try:
            comandos = self.sql.split(";")

            for comando in comandos:
                comando = comando.strip()
                if comando:
                    self.cursor.execute(comando)
            self.conexao.commit()
            return True
        except mysql.connector.Error as erro:
            print("Erro MySQL:", erro)
            if self.conexao:
                self.conexao.rollback()
            return False

        except Exception as erro:
            if self.conexao:
                self.conexao.rollback()
            print("Erro geral:", erro)
            return False
