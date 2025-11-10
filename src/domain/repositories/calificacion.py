from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities.calificacion import Calificacion
from src.domain.entities.pago import Pago


class PagoRepository(ABC):
    @abstractmethod
    def guardar(self, pago: Pago) -> Pago:
        pass

    @abstractmethod
    def obtener_por_id(self, pago_id: int) -> Optional[Pago]:
        pass

    @abstractmethod
    def listar_por_matricula(self, matricula_id: int) -> List[Pago]:
        pass


class CalificacionRepository(ABC):
    @abstractmethod
    def guardar(self, calificacion: Calificacion) -> Calificacion:
        pass

    @abstractmethod
    def obtener_por_id(self, calificacion_id: int) -> Optional[Calificacion]:
        pass

    @abstractmethod
    def obtener_por_matricula(self, matricula_id: int) -> Optional[Calificacion]:
        pass

    @abstractmethod
    def obtener_cursos_aprobados(self, estudiante_id: int) -> List[int]:
        """
        Retorna una lista de IDs de cursos que el estudiante ha aprobado.

        Args:
            estudiante_id: ID del estudiante

        Returns:
            List[int]: Lista de IDs de cursos aprobados
        """
        pass
