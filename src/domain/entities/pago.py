# domain/entities/pago.py

from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Optional


class EstadoPago(Enum):
    PENDIENTE = "PENDIENTE"
    PROCESADO = "PROCESADO"
    RECHAZADO = "RECHAZADO"


@dataclass
class Pago:
    """Entidad que representa un pago"""

    pago_id: Optional[int]
    matricula_id: int
    monto: Decimal
    metodo_pago: str
    fecha_pago: date = field(default_factory=date.today)
    estado: EstadoPago = EstadoPago.PROCESADO
    referencia: Optional[str] = None
    fecha_registro: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        self._validar()

    def _validar(self):
        if self.monto <= 0:
            raise ValueError("El monto debe ser mayor a 0")
        if not self.metodo_pago:
            raise ValueError("El método de pago es obligatorio")

    def procesar(self):
        if self.estado == EstadoPago.PROCESADO:
            raise ValueError("El pago ya fue procesado")
        self.estado = EstadoPago.PROCESADO

    def rechazar(self):
        if self.estado == EstadoPago.PROCESADO:
            raise ValueError("No se puede rechazar un pago procesado")
        self.estado = EstadoPago.RECHAZADO
