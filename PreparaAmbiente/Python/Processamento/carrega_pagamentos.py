import shutil
from pathlib import Path
import pandas as pd
import mysql.connector
import time
from datetime import datetime
import logging


BASE = Path(__file__).parent.parent

LOG_DIR = BASE / "Logs" / "Carrega_PGMT"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "Carrega_pagamentos.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class carrega_pagamentos:

    def __init__(self):

        try:
            logging.info("Inicializando carregamento de pagamentos...")

            base = Path(__file__).parent.parent
            self.processado = base / "Transforma_arquivo"
            self.processado.mkdir(parents=True, exist_ok=True)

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

    def fechar_conexao(self):
        try:
            self.cursor.close()
            self.conexao.close()

            logging.info("Conexão com banco encerrada.")

        except Exception:
            logging.exception("Erro ao fechar conexão.")

    def executar(self):
        while True:
            self.arquivos = list(self.processado.glob("*.csv"))

            if not self.arquivos:
                print("Aguardando arquivo...")
                time.sleep(5)
                continue

            
            if not self.extrai_dados():
                continue

            if not self.carrega_dados():
                continue

            if not self.fechar_conexao():
                continue

    def extrai_dados(self):
        try:
            self.arquivo = self.arquivos[0]

            self.tabela = pd.read_csv(self.arquivo)
            self.tabela["valor_pago"] = self.tabela["valor_pago"].fillna(0)
            self.tabela["juros_pago"] = self.tabela["juros_pago"].fillna(0)
            self.tabela["desconto"] = self.tabela["desconto"].fillna(0)
            self.tabela["data_pagamento"] = pd.to_datetime(self.tabela["data_pagamento"])
            self.tabela = self.tabela.set_index("id_parcela")

            logging.info(f"Arquivo {self.arquivo.name} carregado com sucesso")
            return True

        except Exception:
            logging.exception("Erro ao ler dados")
            return False

    def carrega_dados(self):
        pagamento = None
        try:
            logging.info(f"Iniciando carga do arquivo {self.arquivo.name}")
            for pagamento in self.tabela.index:
                id_parcela = pagamento
                data_pagamento = self.tabela.loc[pagamento, "data_pagamento"].strftime("%Y-%m-%d")
                valor_pago = self.tabela.loc[pagamento, "valor_pago"]
                juros_pago = self.tabela.loc[pagamento, "juros_pago"]
                desconto = self.tabela.loc[pagamento, "desconto"]
                forma_pagamento = self.tabela.loc[pagamento, "forma_pagamento"]
                status = self.tabela.loc[pagamento, "status"]

                q = "INSERT INTO db_loja.pagamentos(id_parcela, data_pagamento, valor_pago, juros_pago, desconto, forma_pagamento, status )VALUES (%s,%s,%s,%s,%s,%s,%s)"

                self.cursor.execute(q, (id_parcela, data_pagamento, valor_pago, juros_pago, desconto, forma_pagamento, status))

            logging.info(f"{len(self.tabela)} registros carregados com sucesso")
            self.conexao.commit()
            logging.info(f"Registros do arquivo {self.arquivo.name} carregados com sucesso")
            return True
        except Exception:
            self.conexao.rollback()
            logging.exception(f"Erro ao carregar o regsitro {pagamento} do arquivo {self.arquivo.name}")
            return False