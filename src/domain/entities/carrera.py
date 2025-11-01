# domain/entities/carrera.py

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Carrera:
    """Entidad que representa una carrera"""

    carrera_id: Optional[int]
    facultad_id: int
    nombre: str
    duracion_semestres: int
    descripcion: Optional[str] = None
    titulo_otorgado: Optional[str] = None
    fecha_registro: datetime = field(default_factory=datetime.now)
    activo: bool = True

    def __post_init__(self):
        self._validar()

    def _validar(self):
        if not self.nombre or len(self.nombre) > 100:
            raise ValueError("Nombre de carrera inválido")
        if self.duracion_semestres <= 0:
            raise ValueError("La duración debe ser mayor a 0 semestres")

    def es_valida_para_nivel(self, nivel_semestre: int) -> bool:
        return 0 < nivel_semestre <= self.duracion_semestres
