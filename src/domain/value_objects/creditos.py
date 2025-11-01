# domain/value_objects/creditos.py
"""
Value Objects for the Domain Layer
Immutable objects that represent descriptive aspects of the domain
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Creditos:
    """Value object para créditos"""

    valor: int

    def __post_init__(self):
        if self.valor <= 0:
            raise ValueError("Los créditos deben ser mayores a 0")
