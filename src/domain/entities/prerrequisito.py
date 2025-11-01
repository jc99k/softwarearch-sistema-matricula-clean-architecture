# domain/entities/prerrequisito.py

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Prerrequisito:
    """Entidad que representa un prerrequisito de curso"""

    prerrequisito_id: Optional[int]
    curso_id: int
    curso_req_id: int
    fecha_registro: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        self._validar()

    def _validar(self):
        if self.curso_id == self.curso_req_id:
            raise ValueError("Un curso no puede ser prerrequisito de sí mismo")
