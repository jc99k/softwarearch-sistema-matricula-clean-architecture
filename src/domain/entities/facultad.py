# domain/entities/facultad.py

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Facultad:
    """Entidad que representa una facultad"""

    facultad_id: Optional[int]
    nombre: str
    descripcion: Optional[str] = None
    ubicacion: Optional[str] = None
    decano: Optional[str] = None
    fecha_registro: datetime = field(default_factory=datetime.now)
    activo: bool = True

    def __post_init__(self):
        self._validar()

    def _validar(self):
        if not self.nombre or len(self.nombre) > 100:
            raise ValueError("Nombre de facultad inválido")

    def cambiar_decano(self, nuevo_decano: str):
        if not nuevo_decano:
            raise ValueError("El nombre del decano no puede estar vacío")
        self.decano = nuevo_decano
