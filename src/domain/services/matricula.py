# domain/services/matricula.py

from typing import List

from src.domain.entities.curso import Curso
from src.domain.entities.estudiante import Estudiante
from src.domain.entities.prerrequisito import Prerrequisito
from src.domain.entities.seccion import Seccion


class MatriculaService:
    @staticmethod
    def puede_matricularse(
        estudiante: Estudiante,
        seccion: Seccion,
        prerrequisitos: List[Prerrequisito],
        historial_aprobados: List[int],
    ) -> bool:
        """
        Verifica si un estudiante puede matricularse en una sección
        """
        if not estudiante.activo:
            return False

        if not seccion.activo:
            return False

        # Verificar prerrequisitos
        for prereq in prerrequisitos:
            if prereq.curso_req_id not in historial_aprobados:
                return False

        return True

    @staticmethod
    def calcular_costo_base(curso: Curso) -> float:
        """
        Calcula el costo base de matrícula basado en los créditos del curso
        """
        return curso.creditos.valor * 100.0  # $100 por crédito
