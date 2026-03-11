from src.domain.entities import Incidente
from src.domain.ports import MessagePublisher

class ReportarIncidente:

    def __init__(self, publisher: MessagePublisher):
        self.publisher = publisher

    def ejecutar(self, incidente: Incidente):

        mensaje = {
            "gravedad": incidente.gravedad,
            "zona": incidente.zona,
            "descripcion": incidente.descripcion
        }

        self.publisher.publicar(mensaje)