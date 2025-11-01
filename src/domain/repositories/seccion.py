# domain/repositories/seccion.py
"""
Repository Interfaces (Abstract Base Classes)
Define the contract for data access without implementation details
"""

from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities.seccion import Seccion


class SeccionRepository(ABC):
    @abstractmethod
    def guardar(self, seccion: Seccion) -> Seccion:
        pass

    @abstractmethod
    def obtener_por_id(self, seccion_id: int) -> Optional[Seccion]:
        pass

    @abstractmethod
    def listar_por_periodo(self, periodo_academico: str) -> List[Seccion]:
        pass

    @abstractmethod
    def listar_por_profesor(
        self, profesor_id: int, periodo_academico: str
    ) -> List[Seccion]:
        pass
