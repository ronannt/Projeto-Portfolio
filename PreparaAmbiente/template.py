from pathlib import Path
from conexao_db import connect


class template:

    def __init__(self):
        print("Iniciando")
        self.q = "SELECT * FROM veiculos ORDER BY id_veiculo DESC LIMIT 1;"

    def teste_conexao(self):
        banco = connect()
        banco.cursor.execute(self.q)
        result = banco.cursor.fetchone()
        print(result)

if __name__ == "__main__":

    try:
        print("Iniciando processamento")
        test = template()
        test.teste_conexao()

    except Exception as erro:
        print(f"Erro crítico processamento: {erro}")