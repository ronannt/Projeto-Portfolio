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
    filename=LOG_DIR / "Carrega_pagamentos.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class carrega_pagamentos:

    def __init__(self):
        self.q = "INSERT INTO db_portfolio.pagamentos(id_parcela, data_pagamento, valor_pago, juros_pago, desconto, forma_pagamento, status_pagamento)VALUES (%s,%s,%s,%s,%s,%s,%s)"
        try:
            logging.info("Inicializando carregamento de pagamentos...")

            base = Path(__file__).parent.parent
            self.carga = base / "Carga"
            self.backup = base / "Backup_processado"

            for caminho in [
                        self.carga, self.backup
                    ]:
                        caminho.mkdir(parents=True, exist_ok=True)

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

        except mysql.connector.Error as erro:
            logging.exception(f"Erro ao conectar no banco de dados: {erro}")
            raise

    def fechar_conexao(self):
        try:
            self.cursor.close()
            self.conexao.close()

            logging.info("Conexão com banco encerrada.")
            return True

        except mysql.connector.Error as erro:
            logging.exception(f"Erro ao fechar conexão. {erro}")
            return False

    def executar(self):
        try:
            while True:
                self.arquivos = list(self.carga.glob("*.csv"))

                if not self.arquivos:
                    print("Aguardando arquivo...")
                    time.sleep(5)
                    continue

                
                if not self.extrai_dados():
                    continue

                if not self.carrega_dados():
                    continue
        finally:
            self.fechar_conexao()
            exit()

    def extrai_dados(self):
        try:
            self.arquivo = self.arquivos[0]

            self.tabela = pd.read_csv(self.arquivo)

            colunas_esperadas = {
                            "id_parcela",
                            "data_pagamento",
                            "valor_pago",
                            "juros_pago",
                            "desconto",
                            "forma_pagamento",
                            "status"
                        }

            faltando = colunas_esperadas - set(self.tabela.columns)

            if faltando:
                raise ValueError(f"Colunas ausentes: {', '.join(faltando)}")

            self.tabela["valor_pago"] = self.tabela["valor_pago"].fillna(0)
            self.tabela["juros_pago"] = self.tabela["juros_pago"].fillna(0)
            self.tabela["desconto"] = self.tabela["desconto"].fillna(0)
            self.tabela["data_pagamento"] = pd.to_datetime(self.tabela["data_pagamento"], errors="coerce")
            self.tabela = self.tabela.set_index("id_parcela")

            if self.tabela["data_pagamento"].isna().any():
                raise ValueError("Existem datas inválidas no arquivo.")

            if self.tabela.empty:
                raise ValueError("Arquivo sem registros.")

            logging.info(f"Arquivo {self.arquivo.name} carregado com sucesso")
            return True

        except Exception as erro:
            logging.exception(f"Erro ao ler dados: {erro}")
            return False

    def carrega_dados(self):
        pagamento = None
        try:
            logging.info(f"Iniciando carga do arquivo {self.arquivo.name}")
            registros = []

            for pagamento in self.tabela.index:
                id_parcela = pagamento
                data_pagamento = self.tabela.loc[pagamento, "data_pagamento"].strftime("%Y-%m-%d")
                valor_pago = self.tabela.loc[pagamento, "valor_pago"]
                juros_pago = self.tabela.loc[pagamento, "juros_pago"]
                desconto = self.tabela.loc[pagamento, "desconto"]
                forma_pagamento = self.tabela.loc[pagamento, "forma_pagamento"]
                status = self.tabela.loc[pagamento, "status"]

                registros.append((
                    id_parcela,
                    data_pagamento,
                    valor_pago,
                    juros_pago,
                    desconto,
                    forma_pagamento,
                    status))
            try:
                self.cursor.executemany(self.q, registros)
            except mysql.connector.Error as erro:
                self.conexao.rollback()
                logging.exception(f"Erro ao inserir registros no banco: {erro}")
                return False

            try:
                self.conexao.commit()
            except mysql.connector.Error as erro:
                self.conexao.rollback()
                logging.exception(f"Erro ao realizar commit: {erro}")
                return False

            quantidade = len(registros)
            logging.info(f"Arquivo {self.arquivo.name} carregado com sucesso ({quantidade} registros).")
            logging.info(f"Carga finalizada para o arquivo {self.arquivo.name}")
            
            if not self.move_backup():
                return False
            return True
        except Exception as erro:
            logging.exception(f"Erro ao carregar o registro {pagamento} do arquivo {self.arquivo.name}: {erro}")
            return False

    def move_backup(self):
        try:
            shutil.move(self.arquivo, self.backup / self.arquivo.name)
            logging.info(f"Arquivo movido para o Backup com sucesso: {self.arquivo.name}")
            return True
        except Exception as erro:
            logging.error(f"Erro ao mover arquivo para o Backup {self.arquivo.name}: {erro}")
            return False

if __name__ == "__main__":

    try:
        logging.info("Iniciando processamento")

        processa_carga = carrega_pagamentos()
        processa_carga.executar()

    except Exception as erro:
        logging.exception(
            f"Erro crítico no processamento de carga: {erro}"
        )