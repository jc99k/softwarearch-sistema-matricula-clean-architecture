from abc import ABC, abstractmethod
from typing import Optional

from src.domain.entities.carrera import Carrera


class CarreraRepository(ABC):
    @abstractmethod
    def guardar(self, carrera: Carrera) -> Carrera: ...

    @abstractmethod
    def obtener_por_id(self, carrera_id: int) -> Optional[Carrera]: ...

    @abstractmethod
    def obtener_todos(self) -> list[Carrera]: ...

    @abstractmethod
    def actualizar(self, carrera: Carrera) -> Carrera: ...

    @abstractmethod
    def eliminar(self, carrera_id: int) -> None: ...
