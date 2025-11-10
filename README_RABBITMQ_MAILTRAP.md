# RabbitMQ + MailTrap Integration Guide

## Overview

This guide explains how to use the RabbitMQ and MailTrap integration for sending enrollment confirmation emails when students are matriculated.

## Architecture Flow

```
1. Student Enrollment Request (POST /matricula)
   ↓
2. MatricularEstudianteUseCase.execute()
   ↓
3. Save matricula to repository
   ↓
4. Publish MatriculaCreatedEvent to RabbitMQ queue
   ↓
5. RabbitMQ Consumer receives message
   ↓
6. Send confirmation email via MailTrap SMTP
```

## Prerequisites

- Python 3.11+
- Docker and Docker Compose
- MailTrap account (for SMTP credentials)

## Setup Instructions

### 1. Install Dependencies

```bash
# Sync dependencies with uv
uv sync

# Or with pip
pip install -e .
```

### 2. Start RabbitMQ with Docker

```bash
# Start RabbitMQ container
docker-compose up -d

# Verify RabbitMQ is running
docker-compose ps
```

RabbitMQ Management UI will be available at: http://localhost:15672
- Username: `guest`
- Password: `guest`

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your MailTrap credentials:

```env
# RabbitMQ Configuration
RABBITMQ_HOST=localhost
RABBITMQ_PORT=5672
RABBITMQ_USERNAME=guest
RABBITMQ_PASSWORD=guest
RABBITMQ_VIRTUAL_HOST=/
RABBITMQ_QUEUE_NAME=matricula_events

# MailTrap SMTP Configuration
MAILTRAP_SMTP_HOST=smtp.mailtrap.io
MAILTRAP_SMTP_PORT=2525
MAILTRAP_SMTP_USERNAME=your_actual_username_here
MAILTRAP_SMTP_PASSWORD=your_actual_password_here
MAILTRAP_FROM_EMAIL=noreply@sistemaacademico.edu
MAILTRAP_FROM_NAME=Sistema Académico
```

**Getting MailTrap Credentials:**
1. Sign up at https://mailtrap.io
2. Go to Email Testing → Inboxes
3. Select your inbox → SMTP Settings
4. Copy your Username and Password

### 4. Start the Application

**Terminal 1 - Start FastAPI Server:**
```bash
python main.py
# or
uvicorn src.infrastructure.adapter.ins.controllers:app --reload
```

The API will be available at: http://localhost:8000
API Documentation: http://localhost:8000/docs

**Terminal 2 - Start RabbitMQ Consumer:**
```bash
python -m src.infrastructure.adapter.in.consumer
```

You should see:
```
Starting Matricula Event Consumer...
Connected to RabbitMQ at localhost:5672
Listening on queue: matricula_events
Starting to consume messages. Press CTRL+C to exit.
```

## Testing the Integration

### 1. Create Test Data

First, create a student, professor, faculty, career, course, and section using the API.

**Example: Create a Student**
```bash
curl -X POST "http://localhost:8000/estudiante" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Juan",
    "apellido": "Pérez",
    "dni": "12345678",
    "email": "juan.perez@example.com",
    "fecha_nacimiento": "2000-01-15",
    "telefono": "+51999888777",
    "direccion": "Av. Ejemplo 123"
  }'
```

### 2. Create an Enrollment (Matrícula)

**Note:** The current implementation has some repositories set to `None` (seccion, curso, calificacion). You'll need to implement these first or modify the use case to work with the available data.

```bash
curl -X POST "http://localhost:8000/matricula" \
  -H "Content-Type: application/json" \
  -d '{
    "estudiante_id": 1,
    "seccion_id": 1
  }'
```

### 3. Expected Behavior

1. **API Response:** Returns the created matricula
2. **RabbitMQ:** Message published to `matricula_events` queue
3. **Consumer Log:** Shows message received and processed
4. **MailTrap:** Email appears in your MailTrap inbox

### 4. Verify in RabbitMQ Management UI

Visit http://localhost:15672 and:
1. Go to "Queues" tab
2. Click on `matricula_events` queue
3. See message statistics (published, delivered, acknowledged)

### 5. Check Email in MailTrap

1. Log in to https://mailtrap.io
2. Go to your inbox
3. You should see the enrollment confirmation email with:
   - Student details
   - Course information
   - Professor name
   - Payment details
   - Schedule (if available)

## Project Structure

```
src/
├── domain/                              # Domain Layer
│   ├── events/
│   │   └── matricula_events.py         # MatriculaCreatedEvent
│   └── services/
│       ├── message_broker.py           # IMessageBroker interface
│       └── notification.py             # INotificationService interface
│
├── application/                         # Application Layer
│   └── port/
│       └── ins/
│           └── use_cases.py            # Updated MatricularEstudianteUseCase
│
└── infrastructure/                      # Infrastructure Layer
    ├── config.py                        # Configuration (env vars)
    └── adapter/
        ├── in/
        │   └── consumer.py             # RabbitMQ consumer
        └── out/
            ├── rabbitmq_broker.py      # RabbitMQ implementation
            └── mailtrap_service.py     # MailTrap implementation
```

## Clean Architecture Principles

### Domain Layer (Business Logic)
- **IMessageBroker:** Interface for message publishing
- **INotificationService:** Interface for sending notifications
- **MatriculaCreatedEvent:** Domain event representing enrollment

### Application Layer (Use Cases)
- **MatricularEstudianteUseCase:** Orchestrates enrollment and publishes events

### Infrastructure Layer (Technical Details)
- **RabbitMQBroker:** Concrete implementation of IMessageBroker
- **MailTrapService:** Concrete implementation of INotificationService
- **Consumer:** Background worker processing events

## Troubleshooting

### RabbitMQ Connection Failed

**Problem:** `Failed to connect to RabbitMQ`

**Solution:**
```bash
# Check if RabbitMQ is running
docker-compose ps

# Restart RabbitMQ
docker-compose restart rabbitmq

# Check logs
docker-compose logs rabbitmq
```

### MailTrap Email Not Received

**Problem:** Consumer processes message but no email in MailTrap

**Solution:**
1. Verify MailTrap credentials in `.env`
2. Check consumer logs for SMTP errors
3. Verify MailTrap account is active
4. Check MailTrap inbox (emails might be in Spam)

### Consumer Not Processing Messages

**Problem:** Messages stuck in queue

**Solution:**
```bash
# Check consumer is running
ps aux | grep consumer

# Restart consumer
# Press CTRL+C in consumer terminal
python -m src.infrastructure.adapter.in.consumer
```

### Missing Repository Error

**Problem:** `'NoneType' object has no attribute 'obtener_por_id'`

**Solution:** Some repositories (seccion, curso, calificacion) are set to `None`. You need to:
1. Implement in-memory versions of these repositories
2. Or create mock data for testing

## Production Considerations

### Security
- [ ] Use environment-specific `.env` files
- [ ] Never commit `.env` to version control
- [ ] Use secrets management (AWS Secrets Manager, HashiCorp Vault)
- [ ] Enable RabbitMQ authentication and TLS
- [ ] Use MailTrap for testing only, switch to SendGrid/AWS SES for production

### Reliability
- [ ] Implement dead letter queues for failed messages
- [ ] Add retry logic with exponential backoff
- [ ] Monitor queue depth and consumer health
- [ ] Set up alerting for failed emails
- [ ] Implement idempotency keys to prevent duplicate emails

### Scalability
- [ ] Run multiple consumer instances
- [ ] Use RabbitMQ clustering
- [ ] Implement circuit breakers
- [ ] Add rate limiting for email sending
- [ ] Consider using Celery for more advanced task management

### Monitoring
- [ ] Add metrics (Prometheus)
- [ ] Set up logging aggregation (ELK stack)
- [ ] Monitor RabbitMQ metrics
- [ ] Track email delivery rates
- [ ] Set up health checks

## Next Steps

1. **Implement Missing Repositories:** Create in-memory implementations for:
   - `InMemorySeccionRepository`
   - `InMemoryCursoRepository`
   - `InMemoryCalificacionRepository`

2. **Add More Event Types:**
   - Payment confirmed
   - Enrollment cancelled
   - Grade posted

3. **Enhance Email Templates:**
   - Add HTML styling
   - Include campus map
   - Add payment QR code

4. **Add Testing:**
   - Unit tests for use cases
   - Integration tests for RabbitMQ
   - Mock tests for email sending

## Resources

- [RabbitMQ Documentation](https://www.rabbitmq.com/documentation.html)
- [MailTrap Documentation](https://help.mailtrap.io/)
- [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [Pika (Python RabbitMQ Client)](https://pika.readthedocs.io/)

## Support

For issues or questions, please:
1. Check the troubleshooting section above
2. Review RabbitMQ and consumer logs
3. Verify all configuration in `.env`
4. Check that all services are running

## License

This project is for educational purposes.
