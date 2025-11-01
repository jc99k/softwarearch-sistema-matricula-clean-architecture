# domain/entities/profesor.py

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from src.domain.value_objects.dni import DNI
from src.domain.value_objects.email import Email


@dataclass
class Profesor:
    """Entidad que representa un profesor"""

    profesor_id: Optional[int]
    nombre: str
    apellido: str
    dni: DNI
    email: Email
    telefono: Optional[str] = None
    especialidad: Optional[str] = None
    titulo_academico: Optional[str] = None
    fecha_registro: datetime = field(default_factory=datetime.now)
    activo: bool = True

    def __post_init__(self):
        self._validar()

    def _validar(self):
        if not self.nombre or len(self.nombre) > 50:
            raise ValueError("Nombre inválido")
        if not self.apellido or len(self.apellido) > 50:
            raise ValueError("Apellido inválido")

    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellido}"

    def desactivar(self):
        self.activo = False

    def activar(self):
        self.activo = True
