#!/bin/bash

# Start RabbitMQ Consumer for Matricula Events
# This script starts the consumer that processes enrollment events and sends emails

echo "=================================================="
echo "Starting Matricula Event Consumer..."
echo "=================================================="
echo ""
echo "This consumer will:"
echo "  ✓ Listen to RabbitMQ queue: matricula_events"
echo "  ✓ Process enrollment events"
echo "  ✓ Send confirmation emails via MailTrap"
echo ""
echo "Press CTRL+C to stop the consumer"
echo "=================================================="
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Please create a .env file with your configuration."
    echo "You can copy .env.example and update the values:"
    echo ""
    echo "  cp .env.example .env"
    echo ""
    exit 1
fi

# Check if RabbitMQ is running
if ! docker ps | grep -q sistema-academico-rabbitmq; then
    echo "⚠️  Warning: RabbitMQ container is not running!"
    echo "Please start RabbitMQ with:"
    echo ""
    echo "  docker-compose up -d"
    echo ""
    read -p "Do you want to start RabbitMQ now? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        docker-compose up -d
        echo "Waiting for RabbitMQ to be ready..."
        sleep 5
    else
        exit 1
    fi
fi

# Start the consumer
python -m src.infrastructure.adapter.in.consumer
