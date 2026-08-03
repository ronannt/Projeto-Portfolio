from pathlib import Path
import sql_schema
import gera_contratos
import gera_parcelas
import gera_pagamentos
import load_sql_clientes
import load_sql_veiculos
import load_sql_contratos
import load_sql_parcelas
from conexao_db import conectar


class prepara_ambiente:

    def __init__(self):
        self.base = Path(__file__).parent.parent

    def executar(self):
        conexao = conectar()
        cursor = conexao.cursor()


        if not sql_schema.schema(conexao, cursor).executar():
            return

        if not gera_contratos.contratos().executar():
            return

        if not gera_parcelas.parcelas().executar():
            return
        
        if not load_sql_clientes.load_clientes(conexao, cursor).executar():
            return
        
        if not load_sql_veiculos.load_veiculos(conexao, cursor).executar():
            return
        
        if not load_sql_contratos.load_contratos(conexao, cursor).executar():
            return
        
        if not load_sql_parcelas.load_parcelas(conexao, cursor).executar():
            return
        
        if not gera_pagamentos.pagamentos(conexao, cursor).executar():
            return

if __name__ == "__main__":

    try:
        prep = prepara_ambiente()
        prep.executar()

    except Exception as erro:
        print(f"Erro: {erro}")