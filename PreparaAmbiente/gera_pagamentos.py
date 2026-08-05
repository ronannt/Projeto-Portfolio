import pandas as pd
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import random
import mysql.connector
from decimal import Decimal
from pathlib import Path


class pagamentos:
    def __init__(self, conexao, cursor):
        self.base = Path(__file__).parent / "Excel"
        
        try:
            self.conexao = conexao
            self.conexao.autocommit = False
            self.cursor = cursor

        except mysql.connector.Error as erro:
            print(f"Erro ao conectar no banco de dados: {erro}")
            raise

    def executar(self):
        data_vencimento = datetime(2026, 1, 20)
        data_inicial = data_vencimento.date()
        print("Iniciando gera_pagamentos")

        for v in range (24):
            if not self.le_dados(data_inicial):
                return True
            if not self.gera_dados():
                return True
            if not self.grava_arquivo(data_inicial):
                return True
            data_inicial = data_inicial + relativedelta(months=1)
        print("Finalizando gera_pagamentos")
        print("-------------------------")
        return True

    def le_dados(self, data_inicial):
        try:
            for c in range(24):
                consulta = (f"SELECT parcelas.id_parcela, parcelas.valor_parcela, parcelas.data_vencimento, contratos.taxa_juros FROM db_portfolio.parcelas JOIN db_portfolio.contratos ON parcelas.id_contrato = contratos.id_contrato WHERE parcelas.data_vencimento = '{data_inicial}';")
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

            for id_parcela, valor, data, taxa in self.resultado:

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

    def grava_arquivo(self, data_inicial):
        try:
            df = pd.DataFrame(self.pagamentos)
            df.to_csv(self.base / "Pagamentos" / f"Pagamentos_{data_inicial.strftime("%Y-%m")}.csv", index=False)
            return True
        
        except Exception as erro:
            print(f"erro ao gravar arquivo: {erro}")
            return False