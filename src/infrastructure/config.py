"""
Configuration module for loading environment variables.
Follows Clean Architecture by keeping configuration in infrastructure layer.
"""
import os
import logging
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for application settings."""

    # RabbitMQ Configuration
    RABBITMQ_HOST: str = os.getenv("RABBITMQ_HOST", "localhost")
    RABBITMQ_PORT: int = int(os.getenv("RABBITMQ_PORT", "5672"))
    RABBITMQ_USERNAME: str = os.getenv("RABBITMQ_USERNAME", "guest")
    RABBITMQ_PASSWORD: str = os.getenv("RABBITMQ_PASSWORD", "guest")
    RABBITMQ_VIRTUAL_HOST: str = os.getenv("RABBITMQ_VIRTUAL_HOST", "/")
    RABBITMQ_QUEUE_NAME: str = os.getenv("RABBITMQ_QUEUE_NAME", "matricula_events")

    # MailTrap Configuration
    MAILTRAP_SMTP_HOST: str = os.getenv("MAILTRAP_SMTP_HOST", "smtp.mailtrap.io")
    MAILTRAP_SMTP_PORT: int = int(os.getenv("MAILTRAP_SMTP_PORT", "2525"))
    MAILTRAP_SMTP_USERNAME: str = os.getenv("MAILTRAP_SMTP_USERNAME", "")
    MAILTRAP_SMTP_PASSWORD: str = os.getenv("MAILTRAP_SMTP_PASSWORD", "")
    MAILTRAP_FROM_EMAIL: str = os.getenv(
        "MAILTRAP_FROM_EMAIL", "noreply@sistemaacademico.edu"
    )
    MAILTRAP_FROM_NAME: str = os.getenv("MAILTRAP_FROM_NAME", "Sistema Académico")

    # Application Configuration
    APP_ENV: str = os.getenv("APP_ENV", "development")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    @classmethod
    def validate(cls) -> None:
        """Validate that required configuration values are set."""
        required_fields = [
            "MAILTRAP_SMTP_USERNAME",
            "MAILTRAP_SMTP_PASSWORD",
        ]

        missing_fields = []
        for field in required_fields:
            value = getattr(cls, field)
            if not value:
                missing_fields.append(field)

        if missing_fields:
            logging.warning(
                f"Missing required configuration: {', '.join(missing_fields)}. "
                "Please set these in your .env file."
            )

    @classmethod
    def is_production(cls) -> bool:
        """Check if running in production environment."""
        return cls.APP_ENV.lower() == "production"


# Configure logging
logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

# Validate configuration on import
Config.validate()
