# domain/entities/matricula.py

from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Optional


class EstadoMatricula(Enum):
    PENDIENTE = "PENDIENTE"
    PAGADO = "PAGADO"
    ANULADO = "ANULADO"
    COMPLETADO = "COMPLETADO"


@dataclass
class Matricula:
    """Entidad que representa una matrícula"""

    matricula_id: Optional[int]
    estudiante_id: int
    seccion_id: int
    costo: Decimal
    fecha_matricula: date = field(default_factory=date.today)
    estado: EstadoMatricula = EstadoMatricula.PENDIENTE
    metodo_pago: Optional[str] = None
    fecha_registro: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        self._validar()

    def _validar(self):
        if self.costo < 0:
            raise ValueError("El costo no puede ser negativo")

    def marcar_como_pagado(self, metodo_pago: str):
        if self.estado == EstadoMatricula.ANULADO:
            raise ValueError("No se puede marcar como pagada una matrícula anulada")
        self.estado = EstadoMatricula.PAGADO
        self.metodo_pago = metodo_pago

    def anular(self):
        if self.estado == EstadoMatricula.COMPLETADO:
            raise ValueError("No se puede anular una matrícula completada")
        self.estado = EstadoMatricula.ANULADO

    def completar(self):
        if self.estado != EstadoMatricula.PAGADO:
            raise ValueError("Solo se pueden completar matrículas pagadas")
        self.estado = EstadoMatricula.COMPLETADO

    def esta_activa(self) -> bool:
        return self.estado not in [EstadoMatricula.ANULADO]
