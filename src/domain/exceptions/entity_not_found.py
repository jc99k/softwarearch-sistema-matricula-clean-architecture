# domain/exceptions/entity_not_found.py
"""
Domain Exceptions
Business rule violations and domain-specific errors
"""

from domain.exceptions.domain import DomainException


class EntityNotFoundException(DomainException):
    """Raised when an entity is not found"""

    pass
