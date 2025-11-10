"""
RabbitMQ message broker implementation.
Infrastructure adapter for publishing messages to RabbitMQ.
"""
import json
import logging
from typing import Dict, Any, Optional
import pika
from pika.exceptions import AMQPConnectionError, AMQPChannelError

from src.domain.services.message_broker import IMessageBroker

logger = logging.getLogger(__name__)


class RabbitMQBroker(IMessageBroker):
    """
    RabbitMQ implementation of the message broker interface.
    Handles connection, channel management, and message publishing.
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 5672,
        username: str = "guest",
        password: str = "guest",
        virtual_host: str = "/",
    ):
        """
        Initialize RabbitMQ connection.

        Args:
            host: RabbitMQ server hostname
            port: RabbitMQ server port
            username: RabbitMQ username
            password: RabbitMQ password
            virtual_host: RabbitMQ virtual host
        """
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.virtual_host = virtual_host
        self.connection: Optional[pika.BlockingConnection] = None
        self.channel: Optional[pika.channel.Channel] = None
        self._connect()

    def _connect(self) -> None:
        """Establish connection to RabbitMQ server."""
        try:
            credentials = pika.PlainCredentials(self.username, self.password)
            parameters = pika.ConnectionParameters(
                host=self.host,
                port=self.port,
                virtual_host=self.virtual_host,
                credentials=credentials,
                heartbeat=600,
                blocked_connection_timeout=300,
            )
            self.connection = pika.BlockingConnection(parameters)
            self.channel = self.connection.channel()
            logger.info(f"Connected to RabbitMQ at {self.host}:{self.port}")
        except AMQPConnectionError as e:
            logger.error(f"Failed to connect to RabbitMQ: {e}")
            raise

    def _ensure_connection(self) -> None:
        """Ensure connection is active, reconnect if necessary."""
        if self.connection is None or self.connection.is_closed:
            logger.warning("Connection lost, reconnecting...")
            self._connect()

    def publish_event(self, queue_name: str, message: Dict[str, Any]) -> bool:
        """
        Publish an event to a RabbitMQ queue.

        Args:
            queue_name: Name of the queue to publish to
            message: Dictionary containing the event data

        Returns:
            bool: True if message was published successfully, False otherwise
        """
        try:
            self._ensure_connection()

            # Declare queue (idempotent operation)
            self.channel.queue_declare(queue=queue_name, durable=True)

            # Convert message to JSON
            message_body = json.dumps(message)

            # Publish message with persistence
            self.channel.basic_publish(
                exchange="",
                routing_key=queue_name,
                body=message_body,
                properties=pika.BasicProperties(
                    delivery_mode=2,  # Make message persistent
                    content_type="application/json",
                ),
            )

            logger.info(f"Published message to queue '{queue_name}': {message}")
            return True

        except (AMQPConnectionError, AMQPChannelError) as e:
            logger.error(f"Failed to publish message to queue '{queue_name}': {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error publishing message: {e}")
            return False

    def close(self) -> None:
        """Close the connection to RabbitMQ."""
        try:
            if self.connection and not self.connection.is_closed:
                self.connection.close()
                logger.info("RabbitMQ connection closed")
        except Exception as e:
            logger.error(f"Error closing RabbitMQ connection: {e}")
