#!/bin/bash

# Quick start script for Docker setup

set -e

echo "=========================================="
echo "Real-Time Twitter Sentiment Analysis"
echo "Docker Quick Start"
echo "=========================================="
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo "Building and starting all services..."
docker-compose up --build -d

echo ""
echo -e "${GREEN}✓${NC} Services started!"
echo ""
echo "Waiting for services to be ready (30 seconds)..."
sleep 30

echo ""
echo "Creating Kafka topic..."
docker exec kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1 2>/dev/null || echo -e "${YELLOW}⚠${NC} Topic may already exist (this is OK)"

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Services are running:"
echo "  - Django Dashboard: http://localhost:8000"
echo "  - MongoDB: localhost:27017"
echo "  - Kafka: localhost:9092"
echo ""
echo "View logs:"
echo "  docker-compose logs -f"
echo ""
echo "Stop services:"
echo "  docker-compose down"
echo ""
echo "=========================================="

