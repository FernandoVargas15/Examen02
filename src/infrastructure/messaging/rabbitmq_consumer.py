import pika
import json
import os
from dotenv import load_dotenv
import mysql.connector

load_dotenv()


def guardar_en_db(gravedad, zona, descripcion):

    conexion = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )

    cursor = conexion.cursor()

    query = """
    INSERT INTO incidentes (gravedad, zona, descripcion)
    VALUES (%s,%s,%s)
    """

    cursor.execute(query, (gravedad, zona, descripcion))

    conexion.commit()
    cursor.close()
    conexion.close()


def guardar_bitacora(mensaje):

    with open("bitacora_emergencia.txt", "a") as f:
        f.write(json.dumps(mensaje) + "\n")


def callback(ch, method, properties, body):

    mensaje = json.loads(body)

    gravedad = mensaje["gravedad"]
    zona = mensaje["zona"]
    descripcion = mensaje["descripcion"]

    print("Incidente recibido:", mensaje)

    guardar_en_db(gravedad, zona, descripcion)

    guardar_bitacora(mensaje)


def iniciar_consumidor():

    credentials = pika.PlainCredentials(
        os.getenv("RABBITMQ_USER"),
        os.getenv("RABBITMQ_PASSWORD")
    )

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=os.getenv("RABBITMQ_HOST"),
            credentials=credentials
        )
    )

    channel = connection.channel()

    channel.queue_declare(queue="incidentes")

    channel.basic_consume(
        queue="incidentes",
        on_message_callback=callback,
        auto_ack=True
    )

    print("Esperando incidentes...")

    channel.start_consuming()


if __name__ == "__main__":
    iniciar_consumidor()