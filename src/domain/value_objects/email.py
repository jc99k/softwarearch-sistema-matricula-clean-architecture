# domain/value_objects/email.py
"""
Value Objects for the Domain Layer
Immutable objects that represent descriptive aspects of the domain
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Email:
    """Value object para email"""

    valor: str

    def __post_init__(self):
        if not self.valor or "@" not in self.valor:
            raise ValueError("Email inválido")
