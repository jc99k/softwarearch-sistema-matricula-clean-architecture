# domain/exceptions/matricula_duplicada.py
"""
Domain Exceptions
Business rule violations and domain-specific errors
"""

from domain.exceptions.duplicate_entity import DuplicateEntityException


class MatriculaDuplicadaException(DuplicateEntityException):
    """Raised when student is already enrolled in a section"""

    pass
