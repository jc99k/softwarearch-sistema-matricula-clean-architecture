"""
MailTrap email service implementation.
Infrastructure adapter for sending emails via MailTrap SMTP.
"""
import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, Any
from jinja2 import Template

from src.domain.services.notification import INotificationService

logger = logging.getLogger(__name__)


class MailTrapService(INotificationService):
    """
    MailTrap implementation of the notification service interface.
    Sends emails using MailTrap SMTP server for testing.
    """

    def __init__(
        self,
        smtp_host: str,
        smtp_port: int,
        smtp_username: str,
        smtp_password: str,
        from_email: str,
        from_name: str = "Sistema Académico",
    ):
        """
        Initialize MailTrap service with SMTP credentials.

        Args:
            smtp_host: MailTrap SMTP server hostname
            smtp_port: MailTrap SMTP server port
            smtp_username: MailTrap SMTP username
            smtp_password: MailTrap SMTP password
            from_email: Sender email address
            from_name: Sender display name
        """
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.smtp_username = smtp_username
        self.smtp_password = smtp_password
        self.from_email = from_email
        self.from_name = from_name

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
            course_info: Dictionary containing course details
            enrollment_details: Dictionary containing enrollment details

        Returns:
            bool: True if email was sent successfully, False otherwise
        """
        try:
            # Create email message
            msg = MIMEMultipart("alternative")
            msg["Subject"] = f"Confirmación de Matrícula - {course_info.get('curso_nombre', 'Curso')}"
            msg["From"] = f"{self.from_name} <{self.from_email}>"
            msg["To"] = student_email

            # Create HTML email body
            html_body = self._create_email_html(
                student_name, course_info, enrollment_details
            )

            # Create plain text version
            text_body = self._create_email_text(
                student_name, course_info, enrollment_details
            )

            # Attach both versions
            part1 = MIMEText(text_body, "plain")
            part2 = MIMEText(html_body, "html")
            msg.attach(part1)
            msg.attach(part2)

            # Send email via SMTP
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_username, self.smtp_password)
                server.send_message(msg)

            logger.info(f"Enrollment confirmation email sent to {student_email}")
            return True

        except smtplib.SMTPException as e:
            logger.error(f"SMTP error sending email to {student_email}: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error sending email to {student_email}: {e}")
            return False

    def _create_email_html(
        self,
        student_name: str,
        course_info: Dict[str, Any],
        enrollment_details: Dict[str, Any],
    ) -> str:
        """Create HTML version of enrollment confirmation email."""
        template = Template("""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background-color: #4CAF50; color: white; padding: 20px; text-align: center; }
        .content { background-color: #f9f9f9; padding: 20px; margin-top: 20px; }
        .detail-row { margin: 10px 0; padding: 10px; background-color: white; }
        .label { font-weight: bold; color: #555; }
        .value { color: #333; }
        .footer { text-align: center; margin-top: 20px; color: #777; font-size: 12px; }
        .highlight { background-color: #fff3cd; padding: 15px; margin: 15px 0; border-left: 4px solid #ffc107; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>¡Matrícula Confirmada!</h1>
        </div>
        <div class="content">
            <p>Estimado/a <strong>{{ student_name }}</strong>,</p>
            <p>Tu matrícula ha sido registrada exitosamente. A continuación, los detalles:</p>

            <h3>📚 Información del Curso</h3>
            <div class="detail-row">
                <span class="label">Curso:</span>
                <span class="value">{{ course_info.curso_nombre }}</span>
            </div>
            <div class="detail-row">
                <span class="label">Código:</span>
                <span class="value">{{ course_info.curso_codigo }}</span>
            </div>
            <div class="detail-row">
                <span class="label">Sección:</span>
                <span class="value">{{ course_info.seccion_codigo }}</span>
            </div>
            <div class="detail-row">
                <span class="label">Profesor:</span>
                <span class="value">{{ course_info.profesor_nombre }}</span>
            </div>

            <h3>💰 Información de Pago</h3>
            <div class="detail-row">
                <span class="label">Costo:</span>
                <span class="value">${{ "%.2f"|format(enrollment_details.costo) }}</span>
            </div>
            <div class="detail-row">
                <span class="label">Estado:</span>
                <span class="value">{{ enrollment_details.estado }}</span>
            </div>
            <div class="detail-row">
                <span class="label">Fecha de Matrícula:</span>
                <span class="value">{{ enrollment_details.fecha_matricula }}</span>
            </div>

            {% if enrollment_details.horario %}
            <h3>🕐 Horario</h3>
            <div class="highlight">
                <strong>{{ enrollment_details.horario }}</strong>
            </div>
            {% endif %}

            <div class="highlight">
                <strong>📌 Importante:</strong> Recuerda completar el pago antes de la fecha límite para confirmar tu inscripción.
            </div>
        </div>
        <div class="footer">
            <p>Este es un correo automático, por favor no responder.</p>
            <p>Sistema Académico © 2025</p>
        </div>
    </div>
</body>
</html>
        """)
        return template.render(
            student_name=student_name,
            course_info=course_info,
            enrollment_details=enrollment_details,
        )

    def _create_email_text(
        self,
        student_name: str,
        course_info: Dict[str, Any],
        enrollment_details: Dict[str, Any],
    ) -> str:
        """Create plain text version of enrollment confirmation email."""
        text = f"""
¡Matrícula Confirmada!

Estimado/a {student_name},

Tu matrícula ha sido registrada exitosamente. A continuación, los detalles:

INFORMACIÓN DEL CURSO
---------------------
Curso: {course_info.get('curso_nombre', 'N/A')}
Código: {course_info.get('curso_codigo', 'N/A')}
Sección: {course_info.get('seccion_codigo', 'N/A')}
Profesor: {course_info.get('profesor_nombre', 'N/A')}

INFORMACIÓN DE PAGO
-------------------
Costo: ${enrollment_details.get('costo', 0):.2f}
Estado: {enrollment_details.get('estado', 'N/A')}
Fecha de Matrícula: {enrollment_details.get('fecha_matricula', 'N/A')}
"""
        if enrollment_details.get('horario'):
            text += f"\nHORARIO\n-------\n{enrollment_details['horario']}\n"

        text += """
IMPORTANTE: Recuerda completar el pago antes de la fecha límite para confirmar tu inscripción.

---
Este es un correo automático, por favor no responder.
Sistema Académico © 2025
        """
        return text
