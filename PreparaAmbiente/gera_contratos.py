import random
import pandas as pd
from pathlib import Path


class contratos:

    def __init__(self):
        self.base = Path(__file__).parent / "Excel"
        self.arquivo_cliente = self.base / "Clientes.csv"
        self.arquivo_veiculos = self.base / "Veiculos.csv"

    def executar(self):
        print("Iniciando gera_contratos")
        if not self.le_clientes():
            return
        if not self.le_veiculos():
            return
        if not self.gera_dados():
            return
        if not self.grava_arquivo():
            return
        print("Finalizando gera_contratos")
        print("-------------------------")
        return True

    def le_clientes(self):    
        try:
            self.tabela_cliente = pd.read_csv(self.arquivo_cliente)
            return True
        except Exception as erro:
            print("Erro ao ler arquivo Clientes:", erro)
            return False

    def le_veiculos(self):
        try:
            self.veiculos = pd.read_csv(self.arquivo_veiculos)
            return True
        except Exception as erro:
            print("Erro ao ler arquivo Veiculos:", erro)
            return False

    def gera_dados(self):
        try:
            contratos = []
            id_contrato = 1
            for cliente in range (len(self.tabela_cliente)):
                id_cliente = self.tabela_cliente.iloc[cliente]
                for i in range(100):
                    numero = random.randint(0, 10)
                    self.veiculo = self.veiculos.iloc[numero]
                    try:

                        percentual_entrada = round(random.uniform(0.1, 0.5), 1)
                        numero_parcelas = random.choice([6, 12, 24])

                        if percentual_entrada <= 0.2:
                            taxa_juros = 1.6
                        elif percentual_entrada > 0.2 and percentual_entrada <= 0.4:
                            taxa_juros = 1.4
                        elif percentual_entrada > 0.4:
                            taxa_juros = 1.2

                        valor_entrada = percentual_entrada * self.veiculo["valor"]
                        valor_financiado = self.veiculo["valor"] - valor_entrada
                        valor_juros = valor_financiado * taxa_juros
                        valor_parcela = valor_juros / numero_parcelas
                            
                        contrato = {
                                "id_contrato": id_contrato,
                                "id_cliente": id_cliente["id_cliente"],
                                "id_veiculo": int(self.veiculo["id_veiculo"]),
                                "valor_entrada": valor_entrada,
                                "valor_financiado": valor_financiado,
                                "taxa_juros": taxa_juros,
                                "numero_parcelas": numero_parcelas,
                                "valor_parcela": round(valor_parcela, 2)
                                }
                        contratos.append(contrato)

                        id_contrato += 1
                    except ValueError as erro:
                        print(f"Erro no cliente: {cliente}, {erro}")
                        return False
            self.df = pd.DataFrame(contratos)
            return True
        except Exception as erro:
            print(f"Erro ao gerar dados: {erro}")
            return False

    def grava_arquivo(self):
        try:
            self.df.to_csv(self.base / "Contratos.csv", index=False)
            return True
        except ValueError as erro:
            print("Erro ao salvar arquivo:", erro)
            return False
            