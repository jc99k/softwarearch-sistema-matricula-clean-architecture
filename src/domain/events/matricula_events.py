"""
Domain events related to student enrollment (matriculation).
Events represent significant business occurrences in the domain.
"""
from dataclasses import dataclass, asdict
from datetime import datetime
from decimal import Decimal
from typing import Dict, Any


@dataclass
class MatriculaCreatedEvent:
    """
    Event raised when a new student enrollment is created.
    This event triggers notifications and other side effects.
    """
    matricula_id: int
    estudiante_id: int
    estudiante_nombre: str
    estudiante_email: str
    seccion_id: int
    curso_nombre: str
    curso_codigo: str
    seccion_codigo: str
    profesor_nombre: str
    costo: Decimal
    periodo_academico: str
    fecha_matricula: datetime
    horario: str = ""  # Format: "Lun-Mie-Vie 10:00-12:00"

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert event to dictionary for serialization.
        Handles Decimal and datetime types for JSON serialization.
        """
        data = asdict(self)
        # Convert Decimal to float for JSON serialization
        data['costo'] = float(self.costo)
        # Convert datetime to ISO format string
        data['fecha_matricula'] = self.fecha_matricula.isoformat()
        return data
