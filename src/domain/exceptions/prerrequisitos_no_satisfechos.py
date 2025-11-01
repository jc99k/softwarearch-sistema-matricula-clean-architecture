# domain/exceptions/prerrequisitos_no_satisfechos.py
"""
Domain Exceptions
Business rule violations and domain-specific errors
"""

from domain.exceptions.business_rule_violation import BusinessRuleViolationException


class PrerrequisitosNoSatisfechosException(BusinessRuleViolationException):
    """Raised when prerequisites are not satisfied"""

    pass
