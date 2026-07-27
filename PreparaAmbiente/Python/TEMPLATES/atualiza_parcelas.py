import mysql.connector

conexao = mysql.connector.connect(
    host='localhost', 
    user='root',
    password='Password@123',
    database='db_loja')

cursor = conexao.cursor()

q = ("")

cursor.close()
conexao.close()

