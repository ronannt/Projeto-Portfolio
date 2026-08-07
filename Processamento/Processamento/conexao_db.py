import mysql.connector

def conectar():
    try:
        return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Password@123")
    except mysql.connector.Error as erro:
        print(f"Erro ao conectar no banco de dados: {erro}")