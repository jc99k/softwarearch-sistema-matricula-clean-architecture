# domain/value_objects/codigo_curso.py
"""
Value Objects for the Domain Layer
Immutable objects that represent descriptive aspects of the domain
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class CodigoCurso:
    """Value object para código de curso"""

    valor: str

    def __post_init__(self):
        if not self.valor or len(self.valor) > 20:
            raise ValueError("Código de curso inválido")
