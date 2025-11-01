# domain/entities/seccion.py

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Optional

from src.domain.value_objects.periodo_academico import PeriodoAcademico


@dataclass
class Seccion:
    """Entidad que representa una sección de curso"""

    seccion_id: Optional[int]
    curso_id: int
    profesor_id: int
    codigo: str
    capacidad_maxima: int
    periodo_academico: PeriodoAcademico
    aula: Optional[str] = None
    horario: Optional[str] = None
    dias: Optional[str] = None
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None
    fecha_registro: datetime = field(default_factory=datetime.now)
    activo: bool = True
    _matriculas_actuales: int = 0

    def __post_init__(self):
        self._validar()

    def _validar(self):
        if not self.codigo or len(self.codigo) > 20:
            raise ValueError("Código de sección inválido")
        if self.capacidad_maxima <= 0:
            raise ValueError("La capacidad máxima debe ser mayor a 0")
        if self.fecha_inicio and self.fecha_fin:
            if self.fecha_inicio >= self.fecha_fin:
                raise ValueError(
                    "La fecha de inicio debe ser anterior a la fecha de fin"
                )

    def tiene_cupos_disponibles(self) -> bool:
        return self._matriculas_actuales < self.capacidad_maxima

    def registrar_matricula(self):
        if not self.tiene_cupos_disponibles():
            raise ValueError("No hay cupos disponibles en esta sección")
        self._matriculas_actuales += 1

    def cancelar_matricula(self):
        if self._matriculas_actuales > 0:
            self._matriculas_actuales -= 1

    def cupos_disponibles(self) -> int:
        return self.capacidad_maxima - self._matriculas_actuales
