import random
import pandas as pd
from pathlib import Path


try:
    arquivo_cliente = Path(__file__).parent.parent / "Excel" / "Clientes.csv"
    tabela_cliente = pd.read_csv(arquivo_cliente)
except Exception as erro:
    print("Erro ao ler arquivo Clientes:", erro)
    exit()

try:
    arquivo_veiculos = Path(__file__).parent.parent / "Excel" / "Veiculos.csv"
    veiculos = pd.read_csv(arquivo_veiculos)
except Exception as erro:
    print("Erro ao ler arquivo Veiculos:", erro)
    exit()

contratos = []
id_contrato = 1    

for cliente in range (len(tabela_cliente)):
    id_cliente = tabela_cliente.iloc[cliente]
    for i in range(100):
        numero = random.randint(0, 10)
        veiculo = veiculos.iloc[numero]
        try:

            percentual_entrada = round(random.uniform(0.1, 0.5), 1)

            numero_parcelas = random.choice([6, 12, 24])

            if percentual_entrada <= 0.2:
                taxa_juros = 1.6
            elif percentual_entrada > 0.2 and percentual_entrada <= 0.4:
                taxa_juros = 1.4
            elif percentual_entrada > 0.4:
                taxa_juros = 1.2

            valor_entrada = percentual_entrada * veiculo["valor"]

            valor_financiado = veiculo["valor"] - valor_entrada

            valor_juros = valor_financiado * taxa_juros

            valor_parcela = valor_juros / numero_parcelas
                
            contrato = {
                    "id_contrato": id_contrato,
                    "id_cliente": id_cliente["id_cliente"],
                    "id_veiculo": int(veiculo["id_veiculo"]),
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

df = pd.DataFrame(contratos)

try:
    df.to_csv(Path(__file__).parent.parent / "Excel" / "Contratos.csv", index=False)
except ValueError as erro:
    print("Erro ao salvar:", erro)