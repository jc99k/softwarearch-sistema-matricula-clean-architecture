# domain/entities/curso.py

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from src.domain.value_objects.codigo_curso import CodigoCurso
from src.domain.value_objects.creditos import Creditos


@dataclass
class Curso:
    """Entidad que representa un curso"""

    curso_id: Optional[int]
    carrera_id: int
    codigo: CodigoCurso
    nombre: str
    creditos: Creditos
    nivel_semestre: int
    descripcion: Optional[str] = None
    fecha_registro: datetime = field(default_factory=datetime.now)
    activo: bool = True

    def __post_init__(self):
        self._validar()

    def _validar(self):
        if not self.nombre or len(self.nombre) > 100:
            raise ValueError("Nombre de curso inválido")
        if self.nivel_semestre <= 0:
            raise ValueError("El nivel de semestre debe ser mayor a 0")
