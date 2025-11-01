# domain/value_objects/nota.py
"""
Value Objects for the Domain Layer
Immutable objects that represent descriptive aspects of the domain
"""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Nota:
    """Value object para nota"""

    valor: Decimal

    def __post_init__(self):
        if self.valor < 0 or self.valor > 20:
            raise ValueError("La nota debe estar entre 0 y 20")

    def esta_aprobado(self) -> bool:
        return self.valor >= 11
