from pathlib import Path
from conexao_db import conectar
import logging
import etl_tratamento
import backup

BASE = Path(__file__).parent.parent

LOG_DIR = BASE / "Logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "LOG_Processamento.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class processa:
    def __init__(self):
        self.base = Path(__file__).parent.parent
        logging.info("Iniciando processamentos...")

    def executar(self):
        logging.info("Iniciando Backup.")
        if not backup.backup().executar():
            logging.info("Backup finalizado.")
            logging.info("---")
            return
        logging.info("Iniciando Tratamento De Dados.")
        if not etl_tratamento.etl_tratamento().executar():
            logging.info("Tratamento De Dados Finalizado")
            logging.info("---")
            return


if __name__ == "__main__":

    try:
        prep = processa()
        prep.executar()

    except Exception as erro:
        print(f"Erro: {erro}")