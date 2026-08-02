from pathlib import Path
import sql_schema
import gera_contratos
import gera_parcelas
import gera_pagamentos
import load_sql_clientes
import load_sql_veiculos
import load_sql_contratos
import load_sql_parcelas


class prepara_ambiente:

    def __init__(self):
        self.base = Path(__file__).parent.parent

    def executar(self):

        if not sql_schema.schema().executar():
            return

        if not gera_contratos.contratos().executar():
            return

        if not gera_parcelas.parcelas().executar():
            return
        
        if not load_sql_clientes.load_clientes().executar():
            return
        
        if not load_sql_veiculos.load_veiculos().executar():
            return
        
        if not load_sql_contratos.load_contratos().executar():
            return
        
        if not load_sql_parcelas.load_parcelas().executar():
            return
        
        '''if not gera_pagamentos.pagamentos().executar():
            return'''

if __name__ == "__main__":

    try:
        prep = prepara_ambiente()
        prep.executar()

    except Exception as erro:
        print(f"Erro: {erro}")