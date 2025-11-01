# domain/exceptions/duplicate_entity.py
"""
Domain Exceptions
Business rule violations and domain-specific errors
"""

from domain.exceptions.domain import DomainException


class DuplicateEntityException(DomainException):
    """Raised when trying to create a duplicate entity"""

    pass
