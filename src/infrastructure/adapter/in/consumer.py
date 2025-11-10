"""
RabbitMQ consumer for processing enrollment events.
Listens to the matricula_events queue and sends confirmation emails.
"""
import json
import logging
import signal
import sys
from typing import Any, Dict

import pika
from pika.exceptions import AMQPConnectionError

from src.infrastructure.adapter.out.mailtrap_service import MailTrapService
from src.infrastructure.config import Config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


class MatriculaEventConsumer:
    """
    Consumer for matricula (enrollment) events from RabbitMQ.
    Processes events by sending confirmation emails via MailTrap.
    """

    def __init__(self):
        """Initialize the consumer with RabbitMQ and MailTrap configurations."""
        self.config = Config
        self.connection = None
        self.channel = None
        self.should_stop = False

        # Initialize MailTrap service
        self.mailtrap_service = MailTrapService(
            smtp_host=self.config.MAILTRAP_SMTP_HOST,
            smtp_port=self.config.MAILTRAP_SMTP_PORT,
            smtp_username=self.config.MAILTRAP_SMTP_USERNAME,
            smtp_password=self.config.MAILTRAP_SMTP_PASSWORD,
            from_email=self.config.MAILTRAP_FROM_EMAIL,
            from_name=self.config.MAILTRAP_FROM_NAME,
        )

        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)

    def _signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully."""
        logger.info(f"Received signal {signum}, shutting down gracefully...")
        self.should_stop = True
        if self.channel:
            self.channel.stop_consuming()

    def connect(self):
        """Establish connection to RabbitMQ server."""
        try:
            credentials = pika.PlainCredentials(
                self.config.RABBITMQ_USERNAME,
                self.config.RABBITMQ_PASSWORD,
            )
            parameters = pika.ConnectionParameters(
                host=self.config.RABBITMQ_HOST,
                port=self.config.RABBITMQ_PORT,
                virtual_host=self.config.RABBITMQ_VIRTUAL_HOST,
                credentials=credentials,
                heartbeat=600,
                blocked_connection_timeout=300,
            )
            self.connection = pika.BlockingConnection(parameters)
            self.channel = self.connection.channel()

            # Declare queue (idempotent)
            self.channel.queue_declare(
                queue=self.config.RABBITMQ_QUEUE_NAME,
                durable=True,
            )

            # Set QoS to process one message at a time
            self.channel.basic_qos(prefetch_count=1)

            logger.info(
                f"Connected to RabbitMQ at {self.config.RABBITMQ_HOST}:{self.config.RABBITMQ_PORT}"
            )
            logger.info(f"Listening on queue: {self.config.RABBITMQ_QUEUE_NAME}")

        except AMQPConnectionError as e:
            logger.error(f"Failed to connect to RabbitMQ: {e}")
            raise

    def process_message(
        self,
        ch: Any,
        method: Any,
        properties: Any,
        body: bytes,
    ):
        """
        Process a single enrollment event message.

        Args:
            ch: Channel
            method: Method with delivery tag
            properties: Message properties
            body: Message body as bytes
        """
        try:
            # Parse message
            message = json.loads(body.decode("utf-8"))
            logger.info(f"Received enrollment event: {message}")

            # Extract event data
            matricula_id = message.get("matricula_id")
            estudiante_nombre = message.get("estudiante_nombre")
            estudiante_email = message.get("estudiante_email")

            # Prepare course info
            course_info = {
                "curso_nombre": message.get("curso_nombre"),
                "curso_codigo": message.get("curso_codigo"),
                "seccion_codigo": message.get("seccion_codigo"),
                "profesor_nombre": message.get("profesor_nombre"),
            }

            # Prepare enrollment details
            enrollment_details = {
                "costo": message.get("costo"),
                "estado": "PENDIENTE",
                "fecha_matricula": message.get("fecha_matricula"),
                "horario": message.get("horario", "Por confirmar"),
            }

            # Send confirmation email
            success = self.mailtrap_service.send_enrollment_confirmation(
                student_name=estudiante_nombre,
                student_email=estudiante_email,
                course_info=course_info,
                enrollment_details=enrollment_details,
            )

            if success:
                logger.info(
                    f"Successfully sent confirmation email for matricula_id={matricula_id} to {estudiante_email}"
                )
                # Acknowledge message
                ch.basic_ack(delivery_tag=method.delivery_tag)
            else:
                logger.error(
                    f"Failed to send email for matricula_id={matricula_id}, rejecting message"
                )
                # Reject and requeue message for retry
                ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse message: {e}")
            # Reject without requeue (malformed message)
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)

        except Exception as e:
            logger.error(f"Error processing message: {e}")
            # Reject and requeue for retry
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

    def start(self):
        """Start consuming messages from the queue."""
        try:
            self.connect()

            # Start consuming
            self.channel.basic_consume(
                queue=self.config.RABBITMQ_QUEUE_NAME,
                on_message_callback=self.process_message,
            )

            logger.info("Starting to consume messages. Press CTRL+C to exit.")
            self.channel.start_consuming()

        except KeyboardInterrupt:
            logger.info("Consumer interrupted by user")
        except Exception as e:
            logger.error(f"Consumer error: {e}")
        finally:
            self.close()

    def close(self):
        """Close the connection to RabbitMQ."""
        try:
            if self.connection and not self.connection.is_closed:
                self.connection.close()
                logger.info("RabbitMQ connection closed")
        except Exception as e:
            logger.error(f"Error closing connection: {e}")


def main():
    """Main entry point for the consumer."""
    logger.info("Starting Matricula Event Consumer...")

    # Validate configuration
    if not Config.MAILTRAP_SMTP_USERNAME or not Config.MAILTRAP_SMTP_PASSWORD:
        logger.error(
            "MailTrap credentials not configured. Please set MAILTRAP_SMTP_USERNAME "
            "and MAILTRAP_SMTP_PASSWORD in your .env file."
        )
        sys.exit(1)

    consumer = MatriculaEventConsumer()
    consumer.start()


if __name__ == "__main__":
    main()
