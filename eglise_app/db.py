import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",       # adapte ton mot de passe
        database="cerf_db"
    )
