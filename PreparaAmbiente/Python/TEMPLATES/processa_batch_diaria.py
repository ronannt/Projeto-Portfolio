import mysql.connector


conexao = mysql.connector.connect(
    host='localhost', 
    user='root',
    password='Password@123',
    database='db_loja')

cursor = conexao.cursor()

dia = input("Data a Processar: ")

q = f"UPDATE parcelas p JOIN pagamentos pg ON p.id_parcela = pg.id_parcela SET p.status_parcela = pg.status WHERE pg.status = 'Pago' AND pg.data_pagamento = '{dia}';"

cursor.execute(q)

print("Parcelas atualizadas:", cursor.rowcount)

conexao.commit()
cursor.close()
conexao.close()