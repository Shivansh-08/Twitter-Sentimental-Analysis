#!/bin/bash
# Wait for Kafka to be ready and create topic

echo "Waiting for Kafka to be ready..."
sleep 30

echo "Creating Kafka topic 'numtest'..."
docker exec kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1 2>/dev/null || echo "Topic may already exist"

echo "Kafka topic created successfully!"

