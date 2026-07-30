import logging
import mysql.connector
from pathlib import Path
import pandas as pd


BASE = Path(__file__).parent.parent

LOG_DIR = BASE / "Logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "Gera_relatorios.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class gera_relatorios:

    def __init__(self):

        self.indicador_financeiro = "SELECT COUNT(*) AS pagamentos, SUM(valor_pago) AS total_pago, SUM(juros_pago) AS total_juros, SUM(desconto) AS total_desconto FROM pagamentos WHERE data_pagamento >= '2026-01-01' AND data_pagamento < '2026-02-01';"
        self.relatorio_parcelas = "SELECT p.status_parcela, COUNT(*) AS quantidade FROM parcelas p INNER JOIN pagamentos pg ON p.id_parcela = pg.id_parcela WHERE pg.data_pagamento >= '2026-01-01' AND pg.data_pagamento < '2026-02-01' GROUP BY p.status_parcela;"
        self.relatorio_forma_pgmt = "SELECT forma_pagamento, COUNT(*) AS quantidade, SUM(valor_pago) AS total FROM pagamentos WHERE data_pagamento >= '2026-01-01' AND data_pagamento < '2026-02-01' GROUP BY forma_pagamento;"
        base = Path(__file__).parent.parent
        self.dir_relatorios = base / "Relatorios"
        self.dir_relatorios.mkdir(parents=True, exist_ok=True)

        try:
            logging.info("Inicializando geração de relatorios...")
            logging.info("Conectando ao banco de dados...")
            self.conexao = mysql.connector.connect(
                host='localhost', 
                user='root',
                password='Password@123',
                database='db_portfolio'
                )
            self.conexao.autocommit = False
            self.cursor = self.conexao.cursor()
            logging.info("Conexao estabelecida.")
            
        except Exception as erro:
            logging.exception(f"Erro ao conectar ao banco de dados: {erro}")
            raise

    def executar(self):
        if not self.consulta_financeiro():
            return

        if not self.gera_financeiro():
            return

        self.fecha_conexao()

    def fecha_conexao(self):
          try:
            self.cursor.close()
            self.conexao.close()
            logging.info("Conexão fechada com sucesso.")
            return True
          
          except Exception as erro:
            logging.exception(f"Erro ao fechar conexao: {erro}")
            return False

    def consulta_financeiro(self):
        try:
            logging.info("Consultando dados de indicadores financeiros.")
            self.cursor.execute(self.indicador_financeiro)
            self.result_fin = self.cursor.fetchone()
            if self.result_fin is None:
                logging.info("Nenhum dado encontrado para o período.")

            return True

        except Exception as erro:
            logging.exception("Erro ao consultar dados.")
            return False
        
    def consulta_parcelas(self):
        try:
            logging.info("Consultando parcelas.")
            self.cursor.execute(self.relatorio_parcelas)
            self.result_parcelas = self.cursor.fetchall()
            if not self.result_parcelas:
                logging.info("Nenhum dado encontrado para o período.")

            return True

        except Exception as erro:
            logging.exception("Erro ao consultar dados.")
            return False
        
    def gera_financeiro(self):
        try:
            logging.info("Gerando Indicadores Financeiros.")
            pagamentos, total_pago, total_juros, total_desconto = self.result_fin
            pagamentos, total_pago, total_juros, total_desconto = self.result_fin
            total_pago = total_pago or 0
            total_juros = total_juros or 0
            total_desconto = total_desconto or 0
            
            pif = pd.DataFrame([self.result_fin], columns=[
                "Quantidade Pagamentos",
                "Total Pago",
                "Total de Juros",
                "Total de Desconto"])

            logging.info(
                f"Indicadores gerados: "
                f"Pagamentos={pagamentos}, "
                f"Total Pago={total_pago}, "
                f"Juros={total_juros}, "
                f"Desconto={total_desconto}")
            
        except Exception as erro:
            logging.exception(f"Erro ao gerar Indicadores Financeiros: {erro}")
            return False
        
        try:
            logging.info("Gerando Resumo Parcelas.")
            colunas = [coluna[0] for coluna in self.cursor.description]
            
            rsp = pd.DataFrame(self.result_parcelas, columns=colunas)

            logging.info(f"Resumo Parcelas com {len(self.result_parcelas)} registros.")
            return True

        except Exception as erro:
            logging.exception(f"Erro ao gerar Resumo Parcelas: {erro}")
            return False

if __name__ == "__main__":

    try:
        gera_rel = gera_relatorios()
        gera_rel.executar()

    except Exception as erro:
        logging.exception(
            f"Erro crítico na geração de relatorios: {erro}"
        )