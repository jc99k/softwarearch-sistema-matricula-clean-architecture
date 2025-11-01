# domain/exceptions/business_rule_violation.py
"""
Domain Exceptions
Business rule violations and domain-specific errors
"""

from domain.exceptions.domain import DomainException


class BusinessRuleViolationException(DomainException):
    """Raised when a business rule is violated"""

    pass
