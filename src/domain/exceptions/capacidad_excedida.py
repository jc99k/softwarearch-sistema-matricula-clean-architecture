# domain/exceptions/invalid_operation.py
"""
Domain Exceptions
Business rule violations and domain-specific errors
"""

from domain.exceptions.business_rule_violation import BusinessRuleViolationException


class CapacidadExcedidaException(BusinessRuleViolationException):
    """Raised when section capacity is exceeded"""

    pass
