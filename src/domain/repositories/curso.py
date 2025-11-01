# domain/repositories/curso.py
"""
Repository Interfaces (Abstract Base Classes)
Define the contract for data access without implementation details
"""

from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities.curso import Curso


class CursoRepository(ABC):
    @abstractmethod
    def guardar(self, curso: Curso) -> Curso:
        pass

    @abstractmethod
    def obtener_por_id(self, curso_id: int) -> Optional[Curso]:
        pass

    @abstractmethod
    def obtener_por_codigo(self, codigo: str) -> Optional[Curso]:
        pass

    @abstractmethod
    def listar_por_carrera(self, carrera_id: int) -> List[Curso]:
        pass

    @abstractmethod
    def obtener_prerrequisitos(self, curso_id: int) -> List[Curso]:
        pass
