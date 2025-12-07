#!/bin/bash

# Real-Time Twitter Sentiment Analysis - Quick Start Script
# This script helps you start all components of the project

set -e

echo "=========================================="
echo "Real-Time Twitter Sentiment Analysis"
echo "Quick Start Script"
echo "=========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check prerequisites
echo "Checking prerequisites..."
echo ""

# Check Docker
if command_exists docker; then
    echo -e "${GREEN}✓${NC} Docker is installed"
else
    echo -e "${RED}✗${NC} Docker is not installed. Please install Docker Desktop."
    exit 1
fi

# Check Python
if command_exists python3; then
    echo -e "${GREEN}✓${NC} Python 3 is installed"
else
    echo -e "${RED}✗${NC} Python 3 is not installed."
    exit 1
fi

# Check MongoDB
if command_exists mongod || pgrep -x mongod > /dev/null; then
    echo -e "${GREEN}✓${NC} MongoDB is installed/running"
else
    echo -e "${YELLOW}⚠${NC} MongoDB may not be running. Please start it manually."
fi

echo ""
echo "=========================================="
echo "Starting Services..."
echo "=========================================="
echo ""

# Start Kafka and Zookeeper
echo "1. Starting Kafka and Zookeeper..."
if docker ps | grep -q kafka1; then
    echo -e "${YELLOW}⚠${NC} Kafka containers already running"
else
    docker-compose -f zk-single-kafka-single.yml up -d
    echo -e "${GREEN}✓${NC} Kafka and Zookeeper started"
    sleep 5
fi

# Create Kafka topic if it doesn't exist
echo ""
echo "2. Creating Kafka topic (if needed)..."
docker exec -it kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1 2>/dev/null || echo -e "${YELLOW}⚠${NC} Topic may already exist (this is OK)"

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Start the Kafka Producer (in a new terminal):"
echo "   cd Kafka-PySpark"
echo "   python3 producer-validation-tweets.py"
echo ""
echo "2. Start the PySpark Consumer (in another terminal):"
echo "   cd Kafka-PySpark"
echo "   python3 consumer-pyspark.py"
echo ""
echo "3. Start the Django Dashboard (in yet another terminal):"
echo "   cd Django-Dashboard"
echo "   python3 manage.py runserver"
echo ""
echo "4. Open your browser to: http://127.0.0.1:8000"
echo ""
echo "=========================================="

