from conexao_db import conectar
from datetime import datetime
import logging
from pathlib import Path
import subprocess
import mysql.connector


BASE = Path(__file__).parent.parent

LOG_DIR = BASE / "Logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "backup.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class backup:

    def __init__(self):
        self.base = Path(__file__).parent.parent
        self.bkp = self.base / "Backup_dmp"
        self.dmp = self.bkp / f"backup_{datetime.now():%Y%m%d_%H%M%S}.sql"
        logging.info("Inicializando Backup.")

    def executar(self):
        if not self.dump_db():
            return
        logging.info("------------------------------")
        logging.info("Backup Finalizado com SUCESSO.")

    def dump_db(self):
        try:
            logging.info("Inicializando Dum.p")
            subprocess.run([
                "D:/MySQL/mysqldump",
                "-u", "root",
                "-pPassword@123",
                "db_portfolio"
            ], stdout=open(self.dmp, "w"))
            return True
        
        except mysql.connector.Error as erro:
            logging.exception(f"Erro ao executar Dump: {erro}")
            return False