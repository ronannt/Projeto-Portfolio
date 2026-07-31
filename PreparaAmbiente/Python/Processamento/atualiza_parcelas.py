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

class atualiza_db:

    def __init__(self):

        self.consulta = "SELECT * FROM pagamentos WHERE data_pagamento >= '2026-01-01' AND data_pagamento < '2026-02-01';"
        self.atualiza = "UPDATE parcelas SET status_parcela = %s WHERE id_parcela = %s;"

        try:
            logging.info("Inicializando atualizacao de parcelas...")
            logging.info("Inicializando conexão com o banco de dados...")

            self.conexao = mysql.connector.connect(
                host='localhost', 
                user='root',
                password='Password@123',
                database='db_portfolio')
            self.conexao.autocommit = False
            self.cursor = self.conexao.cursor()
            logging.info("Conexão estabelecida com sucesso.")

        except mysql.connector.Error as erro:
            logging.exception(f"Erro ao conectar no banco de dados: {erro}")
            raise

    def executar(self):
        if not self.consulta_pagamento():
            return

        if not self.atualiza_parcelas():
            return

        self.fecha_conexao()


    def consulta_pagamento(self):
        try:
            self.status = []
            logging.info("Consultando pagamentos")
            self.cursor.execute(self.consulta)
            self.resultado = self.cursor.fetchall()
            for parcelas in self.resultado:
                parcela_id = parcelas[1]
                parcela_status = parcelas[7]
                self.status.append((parcela_status, parcela_id))
                
            return True

        except Exception as erro:
            logging.exception(f"Erro ao consultar dados: {erro}")
            return False

    def atualiza_parcelas(self):
        try:
            self.cursor.executemany(self.atualiza, self.status)
            self.conexao.commit()

            logging.info(f"Parcelas atualizadas.")
            return True
        
        except mysql.connector.Error as erro:
            self.conexao.rollback()
            logging.exception(f"Erro ao atualizars parcelas: {erro}")
            return False

    def fecha_conexao(self):
          try:
            self.cursor.close()
            self.conexao.close()
            logging.info("Conexão fechada com sucesso.")
            return True
          
          except mysql.connector.Error as erro:
            logging.exception(f"Erro ao fechar conexao: {erro}")
            return False

if __name__ == "__main__":

    try:
        logging.info("Iniciando processamento")

        att = atualiza_db()
        att.executar()

    except Exception as erro:
        logging.exception(
            f"Erro crítico no ETL: {erro}"
        )
