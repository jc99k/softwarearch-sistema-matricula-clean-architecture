# domain/entities/calificacion.py

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from src.domain.value_objects.nota import Nota


class EstadoCalificacion(Enum):
    PENDIENTE = "PENDIENTE"
    APROBADO = "APROBADO"
    DESAPROBADO = "DESAPROBADO"


@dataclass
class Calificacion:
    """Entidad que representa una calificación"""

    calificacion_id: Optional[int]
    matricula_id: int
    nota: Optional[Nota] = None
    observacion: Optional[str] = None
    fecha_registro: datetime = field(default_factory=datetime.now)

    def registrar_nota(self, nota: Nota):
        self.nota = nota

    def esta_aprobado(self) -> bool:
        return self.nota.esta_aprobado() if self.nota else False

    def obtener_estado(self) -> EstadoCalificacion:
        if self.nota is None:
            return EstadoCalificacion.PENDIENTE
        elif self.nota.esta_aprobado():
            return EstadoCalificacion.APROBADO
        else:
            return EstadoCalificacion.DESAPROBADO
