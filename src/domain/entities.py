from dataclasses import dataclass

@dataclass
class Incidente:
    gravedad: str
    zona: str
    descripcion: str