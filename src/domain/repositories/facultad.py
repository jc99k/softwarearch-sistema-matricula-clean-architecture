# src/domain/repositories/facultad.py
from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities.facultad import Facultad


class FacultadRepository(ABC):
    @abstractmethod
    def guardar(self, facultad: Facultad) -> Facultad:
        pass

    @abstractmethod
    def obtener_por_id(self, facultad_id: int) -> Optional[Facultad]:
        pass

    @abstractmethod
    def obtener_todos(self) -> List[Facultad]:
        pass

    @abstractmethod
    def actualizar(self, facultad: Facultad) -> Facultad:
        pass

    @abstractmethod
    def eliminar(self, facultad_id: int) -> None:
        pass
