from fastapi import APIRouter
from src.domain.entities import Incidente
from src.application.use_cases import ReportarIncidente
from src.infrastructure.messaging.rabbitmq_publisher import RabbitMQPublisher
from src.infrastructure.db.mysql_repository import MySQLRepository

router = APIRouter()

publisher = RabbitMQPublisher()
use_case = ReportarIncidente(publisher)

repo = MySQLRepository()

# Post para reportar un incidente y enviarlo a RabbitMQ
@router.post("/incidentes")
def reportar_incidente(incidente: Incidente):

    use_case.ejecutar(incidente)

    return {"mensaje": "Incidente enviado a RabbitMQ"}

# Get para obtener los incidentes desde la base de datos
@router.get("/incidentes")
def obtener_incidentes():

    return repo.obtener_incidentes()