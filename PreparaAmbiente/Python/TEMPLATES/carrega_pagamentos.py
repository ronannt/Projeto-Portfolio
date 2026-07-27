import shutil
from pathlib import Path
import pandas as pd
import mysql.connector


pasta = Path("D:/Projetos/Dados/PagamentosMes/PagamentosMesCSV/")

arquivo = None

conexao = mysql.connector.connect(
    host='localhost', 
    user='root',
    password='Password@123',
    database='db_loja')

cursor = conexao.cursor()

while arquivo is None:

    arquivos = list(pasta.glob("*.csv"))

    if arquivos:
        arquivo = arquivos[0]

        tabela = pd.read_csv(f"{arquivo}")
        tabela["valor_pago"] = tabela["valor_pago"].fillna(0)
        tabela["juros_pago"] = tabela["juros_pago"].fillna(0)
        tabela["desconto"] = tabela["desconto"].fillna(0)
        tabela["data_pagamento"] = pd.to_datetime(tabela["data_pagamento"])
        tabela = tabela.set_index("id_parcela")

        for pagamento in tabela.index:
            id_parcela = pagamento
            data_pagamento = tabela.loc[pagamento, "data_pagamento"].strftime("%Y-%m-%d")
            valor_pago = tabela.loc[pagamento, "valor_pago"]
            juros_pago = tabela.loc[pagamento, "juros_pago"]
            desconto = tabela.loc[pagamento, "desconto"]
            forma_pagamento = tabela.loc[pagamento, "forma_pagamento"]
            status = tabela.loc[pagamento, "status"]

            

            q = (f"INSERT INTO db_loja.pagamentos (id_parcela, data_pagamento, valor_pago, juros_pago, desconto, forma_pagamento, status) VALUES ({id_parcela}, '{data_pagamento}', {valor_pago}, {juros_pago}, {desconto}, '{forma_pagamento}', '{status}')")
            cursor.execute(q)
            
conexao.commit()
cursor.close()
conexao.close()