# Activar entorno virtual
    source venv/bin/activate

# Activar RabbitMQ
    sudo service rabbitmq-server start
    sudo rabbitmq-plugins enable rabbitmq_management
    sudo service rabbitmq-server stop

http://localhost:15672/

# Correr mysql
    mysql -u root -p

# Realizar el get y post

# Creacion de la base de datos
CREATE DATABASE Examen02;

USE Examen02;

CREATE TABLE incidentes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    gravedad VARCHAR(50),
    zona VARCHAR(100),
    descripcion TEXT
);

# Ejecutar Fastapi
    uvicorn src.main:app --reload

# Ejecutar consumidor
    python src/infrastructure/messaging/rabbitmq_consumer.py