import pandas as pd
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import random
import mysql.connector
from decimal import Decimal
from pathlib import Path


class pagamentos:
    def __init__(self):
        self.base = Path(__file__).parent / "Excel"
        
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
        print("Iniciando gera_pagamentos")
        if not self.le_dados():
            return True
        if not self.gera_dados():
            return True
        if not self.grava_arquivo():
            return True
        print("Finalizando gera_pagamentos")
        print("-------------------------")
        return True

    def le_dados(self):
        try:
            data_vencimento = datetime(2026, 1, 20)
            self.data_inicial = data_vencimento.date()

            for c in range(24):
                consulta = (f"SELECT parcelas.id_parcela, parcelas.valor_parcela, parcelas.data_vencimento, contratos.taxa_juros FROM db_portfolio.parcelas JOIN db_portfolio.contratos ON parcelas.id_contrato = contratos.id_contrato WHERE parcelas.data_vencimento = '{self.data_inicial}';")
                self.cursor.execute(consulta)
                self.resultado = self.cursor.fetchall()
                self.quantidade = len(self.resultado)
            return True
        
        except mysql.connector.Error as erro:
            print(f"Erro ao consultar dados: {erro}")
            return False

    def gera_dados(self):
        try:
            dcm = Decimal("0.01")
            self.pagamentos = []

            for r in range(self.quantidade):

                id_parcela, valor, data, taxa = self.resultado[r]
                valor = Decimal(valor)

                diferenca = random.randint(-5, 5)
                taxa_diferenca = Decimal(taxa) / Decimal(1000)
                juros = Decimal("0.00")
                desconto = Decimal("0.00")

                if diferenca < 0:
                    desconto_dia = valor * taxa_diferenca
                    desconto = (desconto_dia * abs(diferenca)).quantize(dcm)
                    valor_pago = (valor - desconto).quantize(dcm)
                
                elif diferenca > 0:
                    juros_dia = valor * taxa_diferenca
                    juros = (juros_dia * abs(diferenca)).quantize(dcm)
                    valor_pago = (valor + desconto).quantize(dcm)
                    
                else:
                    valor_pago = valor

                forma_pagamento = random.choice(["Pix", "Boleto", "App"])
                data_pagamento = data + relativedelta(days=int(diferenca))

                parcela = {
                            "id_parcela": id_parcela,
                            "data_pagamento": data_pagamento,
                            "valor_pago": valor_pago,
                            "juros_pago": juros,
                            "desconto": desconto,
                            "forma_pagamento": forma_pagamento,
                            "status": "Pago",
                        }
                self.pagamentos.append(parcela)
            return True
        
        except Exception as erro:
            print(f"Erro ao gerar dados: {erro}")
            return False

    def grava_arquivo(self):
        try:
            df = pd.DataFrame(self.pagamentos)
            df.to_csv(self.base / "Pagamentos" / f"Pagamentos_{self.data_inicial.strftime("%Y-%m")}.csv", index=False)
            self.data_inicial = self.data_inicial + relativedelta(months=1)
            return True
        
        except Exception as erro:
            print(f"erro ao gravar arquivo: {erro}")
            return False