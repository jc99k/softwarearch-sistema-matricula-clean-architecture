# domain/repositories/matricula.py
"""
Repository Interfaces (Abstract Base Classes)
Define the contract for data access without implementation details
"""

from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities.matricula import Matricula


class MatriculaRepository(ABC):
    @abstractmethod
    def guardar(self, matricula: Matricula) -> Matricula:
        pass

    @abstractmethod
    def obtener_por_id(self, matricula_id: int) -> Optional[Matricula]:
        pass

    @abstractmethod
    def listar_por_estudiante(self, estudiante_id: int) -> List[Matricula]:
        pass

    @abstractmethod
    def listar_por_seccion(self, seccion_id: int) -> List[Matricula]:
        pass

    @abstractmethod
    def existe_matricula(self, estudiante_id: int, seccion_id: int) -> bool:
        pass
