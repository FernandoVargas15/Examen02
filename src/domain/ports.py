from abc import ABC, abstractmethod
from .entities import Incidente

class IncidenteRepository(ABC):

    @abstractmethod
    def guardar(self, incidente: Incidente):
        pass


class MessagePublisher(ABC):

    @abstractmethod
    def publicar(self, mensaje: dict):
        pass