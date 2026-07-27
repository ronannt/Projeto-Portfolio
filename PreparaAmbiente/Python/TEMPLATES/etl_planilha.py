import pandas as pd

# ler a planilha
tabela = pd.read_excel("D:/Projetos/Dados/planilha_pagamentos.xlsx")

# remover espaços
tabela['Data_Pagamento'] = tabela['Data_Pagamento'].astype(str).str.strip()

# transformar strings vazias em None
tabela.loc[tabela['Data_Pagamento'] == '', 'Data_Pagamento'] = None

# transformar NaN em Null
tabela['Data_Pagamento'] = tabela['Data_Pagamento'].where(pd.notnull(tabela['Data_Pagamento']), "Null")

tabela.to_excel("D:/Projetos/Dados/formatado_planilha_pagamentos.xlsx", index=False)
formatado_tabela =  pd.read_excel("D:/Projetos/Dados/formatado_planilha_pagamentos.xlsx")
print(formatado_tabela)