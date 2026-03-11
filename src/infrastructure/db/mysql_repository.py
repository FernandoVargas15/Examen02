import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

class MySQLRepository:

    def obtener_incidentes(self):

        conexion = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE")
        )

        cursor = conexion.cursor(dictionary=True)

        cursor.execute("SELECT * FROM incidentes")

        resultados = cursor.fetchall()

        cursor.close()
        conexion.close()

        return resultados