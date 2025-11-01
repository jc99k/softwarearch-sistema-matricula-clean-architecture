# domain/value_objects/periodo_academico.py
"""
Value Objects for the Domain Layer
Immutable objects that represent descriptive aspects of the domain
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class PeriodoAcademico:
    """Value object para período académico"""

    valor: str

    def __post_init__(self):
        if not self.valor or len(self.valor) > 20:
            raise ValueError("Período académico inválido")
