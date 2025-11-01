# domain/exceptions/invalid_operation.py
"""
Domain Exceptions
Business rule violations and domain-specific errors
"""

from domain.exceptions.domain import DomainException


class InvalidOperationException(DomainException):
    """Raised when an operation is not valid in the current state"""

    pass
