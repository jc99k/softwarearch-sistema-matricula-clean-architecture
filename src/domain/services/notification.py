"""
Notification service interface (port) in domain layer.
Defines the contract for sending notifications.
"""
from abc import ABC, abstractmethod
from typing import Dict, Any


class INotificationService(ABC):
    """Interface for notification services following Clean Architecture principles."""

    @abstractmethod
    def send_enrollment_confirmation(
        self,
        student_name: str,
        student_email: str,
        course_info: Dict[str, Any],
        enrollment_details: Dict[str, Any],
    ) -> bool:
        """
        Send enrollment confirmation email to student.

        Args:
            student_name: Full name of the student
            student_email: Email address of the student
            course_info: Dictionary containing course details (name, code, section, professor)
            enrollment_details: Dictionary containing enrollment details (cost, date, status, schedule)

        Returns:
            bool: True if email was sent successfully, False otherwise
        """
        pass
