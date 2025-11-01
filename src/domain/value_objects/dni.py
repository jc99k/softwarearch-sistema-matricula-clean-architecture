# domain/value_objects/dni.py
"""
Value Objects for the Domain Layer
Immutable objects that represent descriptive aspects of the domain
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class DNI:
    """Value object para DNI"""

    valor: str

    def __post_init__(self):
        if not self.valor or len(self.valor) > 20:
            raise ValueError("DNI inválido")
