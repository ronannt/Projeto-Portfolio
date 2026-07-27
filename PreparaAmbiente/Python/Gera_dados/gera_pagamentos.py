import pandas as pd
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import random
import mysql.connector
from decimal import Decimal
from pathlib import Path


try:
    conexao = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Password@123',
        database='db_portfolio'
    )
    cursor = conexao.cursor()
except Exception as erro:
    print("Erro ao conectar:", erro)
    exit()

data_vencimento = datetime(2026, 1, 20)
data_inicial = data_vencimento.date()
pagamentos = []

for c in range(24):
    consulta = (f"SELECT parcelas.id_parcela, parcelas.valor_parcela, parcelas.data_vencimento, contratos.taxa_juros FROM db_portfolio.parcelas JOIN db_portfolio.contratos ON parcelas.id_contrato = contratos.id_contrato WHERE parcelas.data_vencimento = '{data_inicial}';")
    pagamentos = []
    cursor.execute(consulta)
    resultado = cursor.fetchall()
    quantidade = len(resultado)

    dcm = Decimal("0.01")

    for r in range(quantidade):

        id_parcela, valor, data, taxa = resultado[r]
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
        pagamentos.append(parcela)
    
    df = pd.DataFrame(pagamentos)
    df.to_csv(Path(__file__).parent.parent / "Excel" / "Pagamentos" / f"Pagamentos_{data_inicial.strftime("%Y-%m")}.csv", index=False)
    data_inicial = data_inicial + relativedelta(months=1)

cursor.close()
conexao.close()