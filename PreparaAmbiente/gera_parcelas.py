import pandas as pd
from datetime import datetime
from dateutil.relativedelta import relativedelta
from pathlib import Path


class parcelas:

    def __init__(self):
        self.base = Path(__file__).parent / "Excel"
        self.arquivo_contratos = self.base / "Contratos.csv"

    def executar(self):
        print("Iniciando gera_parcelas")
        if not self.le_parcela():
            return
        if not self.gera_dados():
            return
        if not self.grava_arquivo():
            return
        print("Finalizando gera_parcelas")
        print("-------------------------")
        return True


    def le_parcela(self):
        try:
            self.tabela_contratos= pd.read_csv(self.arquivo_contratos)
            return True
        
        except Exception as erro:
            print("Erro ao ler arquivo Contratos:", erro)
            return False

    def gera_dados(self):
        try:
            data = datetime(2026, 1, 20)
            data_inicial = data.date()
            parcelas = []
            tabela = self.tabela_contratos.set_index('id_contrato')
            id_parcela = 1


            for contrato in tabela.index:
                numero_parcelas = int(tabela.loc[contrato, 'numero_parcelas'])
                valor_parcela = tabela.loc[contrato, "valor_parcela"]
                
                for nuemero_parcela in range(1, numero_parcelas + 1):
                    parcela = {
                            "id_parcela": id_parcela,
                            "id_contrato": contrato,
                            "numero_parcela": nuemero_parcela,
                            "valor_parcela": valor_parcela,
                            "data_vencimento": data_inicial + relativedelta(months=nuemero_parcela-1),
                            "status": "Pendente",
                        }
                    id_parcela += 1
                    parcelas.append(parcela)

            self.df = pd.DataFrame(parcelas)
            return True
        
        except Exception as erro:
            print(f"Erro ao gerar arquivo: {erro}")
            return False

    def grava_arquivo(self):
        try:
            self.df.to_csv(self.base / "Parcelas.csv", index=False)
            return True
        
        except ValueError as erro:
            print("Erro ao salvar:", erro)
            return False