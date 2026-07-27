import pandas as pd
from pathlib import Path
import time
from datetime import datetime
import shutil
import logging


BASE = Path(__file__).parent.parent

LOG_DIR = BASE / "Logs" / "ETL"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class etl_tratamento:

    def __init__(self):

        logging.info("Inicializando ETL")

        base = Path(__file__).parent.parent
        self.pasta = base / "Recebe_arquivo"
        self.backup = base / "Backup"
        self.processado = base / "Transforma_arquivo"

        for caminho in [
            self.pasta, self.backup, self.processado
        ]:
            caminho.mkdir(parents=True, exist_ok=True)

    def executar(self):
        while True:
            arquivos = list(self.pasta.glob("*.csv"))

            if not arquivos:
                print("Aguardando arquivo...")
                time.sleep(5)
                continue

            self.arquivo = arquivos[0]

            if not self.transforma_arquivo():
                continue

            if not self.salva_formatado():
                continue

            if not self.move_backup():
                continue

    def transforma_arquivo(self):
        try:
            self.tabela = pd.read_csv(self.arquivo)

            for coluna in ["valor_pago", "juros_pago", "desconto"]: 
                self.tabela[coluna] = (self.tabela[coluna] .astype(str) .str.replace(",", ".", regex=False))
            logging.info(f"Arquivo transformado com sucesso: {self.arquivo.name}")
            return True
        
        except Exception as erro:
                logging.error(f"Erro ao transformar {self.arquivo.name}: {erro}")
                time.sleep(5)
                return False

    def salva_formatado(self):
        data = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
        try:
            self.tabela.to_csv(self.processado / f"Formatado_{str(data)}.csv", index=False)
            logging.info(f"Arquivo formatado salvo Formatado_{str(data)}.csv")
            return True
        
        except Exception as erro:
            logging.error(f"Erro ao salvar arquivo transformado Formatado_{str(data)}.csv: {erro}")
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

        etl = etl_tratamento()
        etl.executar()

    except Exception as erro:
        logging.exception(
            f"Erro crítico no ETL: {erro}"
        )