#!/bin/bash

# Quick Start Script for Sistema Académico with RabbitMQ & MailTrap
# This script helps start all necessary components

echo "=================================================="
echo "Sistema Académico - Quick Start"
echo "=================================================="
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found!"
    echo ""
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your MailTrap credentials:"
    echo "   - MAILTRAP_SMTP_USERNAME"
    echo "   - MAILTRAP_SMTP_PASSWORD"
    echo ""
    echo "Get your credentials from: https://mailtrap.io"
    echo ""
    read -p "Press Enter after updating .env to continue..."
fi

# Start RabbitMQ
echo "Step 1: Starting RabbitMQ..."
docker-compose up -d
echo "✓ RabbitMQ started"
echo "  Management UI: http://localhost:15672 (guest/guest)"
echo ""

# Wait for RabbitMQ to be ready
echo "Waiting for RabbitMQ to be ready..."
sleep 5
echo "✓ RabbitMQ is ready"
echo ""

# Install dependencies
echo "Step 2: Installing dependencies..."
if command -v uv &> /dev/null; then
    uv sync
else
    pip install -e .
fi
echo "✓ Dependencies installed"
echo ""

echo "=================================================="
echo "✓ System is ready!"
echo "=================================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Start the FastAPI server (in a new terminal):"
echo "   python main.py"
echo ""
echo "2. Start the RabbitMQ consumer (in another terminal):"
echo "   ./start_consumer.sh"
echo "   or: python -m src.infrastructure.adapter.in.consumer"
echo ""
echo "3. Access the API documentation:"
echo "   http://localhost:8000/docs"
echo ""
echo "4. View RabbitMQ Management:"
echo "   http://localhost:15672"
echo ""
echo "5. Check emails in MailTrap:"
echo "   https://mailtrap.io"
echo ""
echo "=================================================="
