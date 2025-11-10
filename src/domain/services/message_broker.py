"""
Message broker interface (port) in domain layer.
Defines the contract for publishing messages to a message queue.
"""
from abc import ABC, abstractmethod
from typing import Dict, Any


class IMessageBroker(ABC):
    """Interface for message broker services following Clean Architecture principles."""

    @abstractmethod
    def publish_event(
        self,
        queue_name: str,
        message: Dict[str, Any]
    ) -> bool:
        """
        Publish an event to a message queue.

        Args:
            queue_name: Name of the queue to publish to
            message: Dictionary containing the event data

        Returns:
            bool: True if message was published successfully, False otherwise
        """
        pass

    @abstractmethod
    def close(self) -> None:
        """Close the connection to the message broker."""
        pass
