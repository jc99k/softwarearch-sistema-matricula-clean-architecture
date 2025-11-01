from abc import ABC, abstractmethod
from typing import Optional

from src.domain.entities.profesor import Profesor


class ProfesorRepository(ABC):
    @abstractmethod
    def guardar(self, profesor: Profesor) -> Profesor: ...

    @abstractmethod
    def obtener_por_id(self, profesor_id: int) -> Optional[Profesor]: ...

    @abstractmethod
    def obtener_todos(self) -> list[Profesor]: ...

    @abstractmethod
    def actualizar(self, profesor: Profesor) -> Profesor: ...

    @abstractmethod
    def eliminar(self, profesor_id: int) -> None: ...
