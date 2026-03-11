import pika
import json
import os
from dotenv import load_dotenv

load_dotenv()

class RabbitMQPublisher:

    def __init__(self):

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

        self.channel = connection.channel()

        self.channel.queue_declare(queue="incidentes")

    def publicar(self, mensaje: dict):

        self.channel.basic_publish(
            exchange='',
            routing_key='incidentes',
            body=json.dumps(mensaje)
        )