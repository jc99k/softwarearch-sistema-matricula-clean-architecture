# domain/services/calificacion.py

from typing import List

from domain.entities import Calificacion


class CalificacionService:
    @staticmethod
    def calcular_promedio(calificaciones: List[Calificacion]) -> float:
        """
        Calcula el promedio de las calificaciones
        """
        notas_validas = [c.nota.valor for c in calificaciones if c.nota is not None]
        if not notas_validas:
            return 0.0
        return sum(notas_validas) / len(notas_validas)
