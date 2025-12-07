# Docker Setup Guide

This guide explains how to run the Real-Time Twitter Sentiment Analysis project entirely in Docker.

## Prerequisites

- Docker Desktop installed and running
- Docker Compose (usually included with Docker Desktop)
- At least 4GB of available RAM (recommended: 8GB)

## Quick Start

1. **Build and start all services:**
   ```bash
   docker-compose up --build
   ```

2. **Create Kafka topic (in a new terminal):**
   ```bash
   docker exec -it kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
   ```

3. **Access the dashboard:**
   - Open your browser to: http://localhost:8000

## Detailed Steps

### Step 1: Build and Start Services

```bash
# Build all images and start containers
docker-compose up --build -d

# View logs
docker-compose logs -f
```

This will start:
- **Zookeeper** (port 2181)
- **Kafka** (ports 9092, 29092)
- **MongoDB** (port 27017)
- **Kafka Producer** (reads from CSV and sends to Kafka)
- **Kafka Consumer** (PySpark - processes tweets and stores in MongoDB)
- **Django Dashboard** (port 8000)

### Step 2: Create Kafka Topic

Wait about 30 seconds for Kafka to be fully ready, then create the topic:

```bash
docker exec -it kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
```

Verify the topic was created:

```bash
docker exec -it kafka1 kafka-topics --list --bootstrap-server localhost:9092
```

### Step 3: Monitor Services

**View all logs:**
```bash
docker-compose logs -f
```

**View specific service logs:**
```bash
docker-compose logs -f kafka-consumer
docker-compose logs -f kafka-producer
docker-compose logs -f django-dashboard
```

**Check container status:**
```bash
docker-compose ps
```

### Step 4: Access the Dashboard

- **Main Dashboard:** http://localhost:8000
- **Text Classification:** http://localhost:8000/classify

## Service Details

### Container Names and Ports

| Service | Container Name | Ports | Description |
|---------|---------------|-------|-------------|
| Zookeeper | zoo1 | 2181 | Kafka coordination |
| Kafka | kafka1 | 9092, 29092 | Message broker |
| MongoDB | mongodb | 27017 | Database |
| Producer | kafka-producer | - | Sends tweets to Kafka |
| Consumer | kafka-consumer | - | Processes tweets with ML model |
| Django | django-dashboard | 8000 | Web dashboard |

### Environment Variables

Services use environment variables for configuration:

- `KAFKA_BOOTSTRAP_SERVERS`: Kafka broker address (default: kafka1:19092)
- `MONGODB_HOST`: MongoDB hostname (default: mongodb)
- `MONGODB_PORT`: MongoDB port (default: 27017)

## Troubleshooting

### Issue: Containers won't start

**Check Docker resources:**
- Ensure Docker Desktop has enough memory allocated (at least 4GB)
- Check if ports are already in use:
  ```bash
  lsof -i :8000
  lsof -i :9092
  lsof -i :27017
  ```

### Issue: Kafka topic creation fails

**Wait longer for Kafka to be ready:**
```bash
# Check Kafka logs
docker-compose logs kafka1

# Try creating topic again after 30-60 seconds
docker exec -it kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
```

### Issue: Consumer not processing messages

**Check consumer logs:**
```bash
docker-compose logs kafka-consumer
```

**Verify Kafka topic has messages:**
```bash
docker exec -it kafka1 kafka-console-consumer --bootstrap-server localhost:9092 --topic numtest --from-beginning
```

### Issue: Django can't connect to MongoDB

**Check MongoDB is running:**
```bash
docker-compose ps mongodb
docker-compose logs mongodb
```

**Test MongoDB connection:**
```bash
docker exec -it mongodb mongosh --eval "db.adminCommand('ping')"
```

### Issue: Model not found

**Verify model files are in the correct location:**
```bash
docker exec -it kafka-consumer ls -la /app/logistic_regression_model.pkl
```

### Issue: Out of memory errors

**Increase Docker Desktop memory:**
- Docker Desktop → Settings → Resources → Memory
- Increase to at least 6-8GB

## Stopping Services

**Stop all services:**
```bash
docker-compose down
```

**Stop and remove volumes (clears MongoDB data):**
```bash
docker-compose down -v
```

**Stop specific service:**
```bash
docker-compose stop kafka-producer
```

## Rebuilding After Code Changes

If you modify code, rebuild the affected service:

```bash
# Rebuild specific service
docker-compose build django-dashboard
docker-compose up -d django-dashboard

# Rebuild all services
docker-compose up --build -d
```

## Viewing Data

**Access MongoDB directly:**
```bash
docker exec -it mongodb mongosh
use bigdata_project
db.tweets.find().pretty()
```

**View Kafka messages:**
```bash
docker exec -it kafka1 kafka-console-consumer --bootstrap-server localhost:9092 --topic numtest --from-beginning
```

## Development Tips

1. **View real-time logs:**
   ```bash
   docker-compose logs -f --tail=100
   ```

2. **Restart a specific service:**
   ```bash
   docker-compose restart kafka-consumer
   ```

3. **Execute commands in a container:**
   ```bash
   docker exec -it django-dashboard python manage.py shell
   ```

4. **Check resource usage:**
   ```bash
   docker stats
   ```

## Clean Up

**Remove all containers, networks, and volumes:**
```bash
docker-compose down -v
docker system prune -a
```

## Architecture

```
┌─────────────┐
│   Producer  │ → Kafka → ┌──────────────┐ → MongoDB
│  (CSV File) │           │   Consumer   │
└─────────────┘           │   (PySpark)  │
                          └──────────────┘
                                  ↓
                          ┌──────────────┐
                          │    Django    │
                          │   Dashboard  │
                          └──────────────┘
```

All services communicate through Docker's internal network (`sentiment-network`).

## Next Steps

- Monitor the dashboard at http://localhost:8000
- Check logs to see real-time processing
- Use the `/classify` endpoint to classify custom text
- Explore MongoDB data using MongoDB Compass or mongosh

Happy analyzing! 🚀

