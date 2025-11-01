# src/application/port/out/repositories.py
from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities.matricula import Matricula


class MatriculaRepository(ABC):
    """Output port for matricula repository"""

    @abstractmethod
    def guardar(self, matricula: Matricula) -> Matricula:
        pass

    @abstractmethod
    def obtener_por_id(self, matricula_id: int) -> Optional[Matricula]:
        pass

    @abstractmethod
    def obtener_por_estudiante_y_seccion(
        self, estudiante_id: int, seccion_id: int
    ) -> Optional[Matricula]:
        pass

    @abstractmethod
    def listar_por_estudiante(self, estudiante_id: int) -> List[Matricula]:
        pass
