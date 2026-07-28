import shutil
from pathlib import Path
import pandas as pd
import mysql.connector
import time
from datetime import datetime
import logging


BASE = Path(__file__).parent.parent

LOG_DIR = BASE / "Logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "Atualiza_parcelas.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class atualiza_parcelas:

    def __init__(self):
        try:
            logging.info("Inicializando atualizacao de parcelas...")

            #base = Path(__file__).parent.parent

            logging.info("Diretório de processamento criado/verificado.")
            logging.info("Inicializando conexão com o banco de dados...")

            self.conexao = mysql.connector.connect(
                host='localhost', 
                user='root',
                password='Password@123',
                database='db_portfolio')
            self.conexao.autocommit = False
            self.cursor = self.conexao.cursor()
            logging.info("Conexão estabelecida com sucesso.")

        except Exception as erro:
            logging.exception(f"Erro ao conectar no banco de dados: {erro}")
            raise

    def fecha_conexao(self):
          try:
            self.conexao.close()
            self.cursor.close()
            logging.info("Conexão fechada com sucesso.")
            return True
          except Exception:
            logging.exception("Erro ao fechar conexao.")
            return False
