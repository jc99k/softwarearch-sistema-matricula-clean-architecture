from abc import ABC, abstractmethod
from typing import Optional

from src.domain.entities.estudiante import Estudiante


class EstudianteRepository(ABC):
    @abstractmethod
    def guardar(self, estudiante: Estudiante) -> Estudiante: ...

    @abstractmethod
    def obtener_por_id(self, estudiante_id: int) -> Optional[Estudiante]: ...

    @abstractmethod
    def obtener_todos(self) -> list[Estudiante]: ...

    @abstractmethod
    def actualizar(self, estudiante: Estudiante) -> Estudiante: ...

    @abstractmethod
    def eliminar(self, estudiante_id: int) -> None: ...
