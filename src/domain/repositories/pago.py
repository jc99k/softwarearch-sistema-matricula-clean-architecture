# domain/repositories/pago.py
"""
Repository Interfaces (Abstract Base Classes)
Define the contract for data access without implementation details
"""

from abc import ABC, abstractmethod
from typing import List, Optional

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
