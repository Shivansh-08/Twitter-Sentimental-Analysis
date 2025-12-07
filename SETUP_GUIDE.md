# Real-Time Twitter Sentiment Analysis - Setup & Run Guide

This guide will help you set up and run the Real-Time Twitter Sentiment Analysis project step by step.

## Prerequisites

Before starting, ensure you have the following installed:

1. **Docker Desktop** - For running Kafka and Zookeeper
2. **Python 3.8+** - Check with `python3 --version`
3. **MongoDB** - Database for storing sentiment analysis results
4. **Java 8 or 11** - Required for PySpark (check with `java -version`)

## Step 1: Install Python Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

Or if you're using Python 3 specifically:

```bash
pip3 install -r requirements.txt
```

**Note:** If you encounter issues installing PySpark, you may need to install Java first. On macOS:
```bash
brew install openjdk@11
```

## Step 2: Start MongoDB

### On macOS:
```bash
# Start MongoDB service
brew services start mongodb-community

# Or if using MongoDB installed via other means:
mongod --config /usr/local/etc/mongod.conf
```

### On Linux:
```bash
sudo systemctl start mongod
```

### Verify MongoDB is running:
- Open MongoDB Compass (recommended GUI tool) and connect to `mongodb://localhost:27017`
- Or check via terminal: `mongosh` or `mongo`

## Step 3: Start Kafka and Zookeeper

1. **Start Docker Desktop** (if not already running)

2. **Start Kafka and Zookeeper using Docker Compose:**
   ```bash
   docker-compose -f zk-single-kafka-single.yml up -d
   ```

3. **Verify containers are running:**
   ```bash
   docker ps
   ```
   You should see `zoo1` and `kafka1` containers running.

4. **Create Kafka topic:**
   ```bash
   docker exec -it kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
   ```

5. **Verify topic was created:**
   ```bash
   docker exec -it kafka1 kafka-topics --describe --topic numtest --bootstrap-server localhost:9092
   ```

## Step 4: Run the Kafka Producer (Data Ingestion)

Open a new terminal window and navigate to the Kafka-PySpark directory:

```bash
cd Kafka-PySpark
python3 producer-validation-tweets.py
```

This will start reading tweets from `twitter_validation.csv` and sending them to Kafka. You should see messages being sent every 3 seconds.

**Keep this terminal running!**

## Step 5: Run the PySpark Consumer (Sentiment Analysis)

Open another new terminal window and navigate to the Kafka-PySpark directory:

```bash
cd Kafka-PySpark
python3 consumer-pyspark.py
```

This will:
- Consume tweets from Kafka
- Process them using the trained ML model
- Store results in MongoDB

You should see output like:
```
-> Tweet: [tweet content]
-> preprocessed_tweet: [cleaned text]
-> Predicted Sentiment: [0/1/2/3]
-> Predicted Sentiment classname: [Negative/Positive/Neutral/Irrelevant]
```

**Keep this terminal running!**

## Step 6: Run the Django Dashboard

Open yet another new terminal window and navigate to the Django-Dashboard directory:

```bash
cd Django-Dashboard

# Collect static files (first time only, or after static file changes)
python3 manage.py collectstatic --noinput

# Run the Django development server
python3 manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

## Step 7: Access the Dashboard

Open your web browser and navigate to:

- **Main Dashboard:** http://127.0.0.1:8000/
- **Text Classification:** http://127.0.0.1:8000/classify

The dashboard will show:
- Real-time sentiment analysis results
- Statistics and charts
- A table of tweets with their predicted sentiments
- Word frequency visualizations

## Troubleshooting

### Issue: PySpark not working
- **Solution:** Ensure Java is installed and `JAVA_HOME` is set:
  ```bash
  export JAVA_HOME=$(/usr/libexec/java_home)
  ```

### Issue: Kafka connection errors
- **Solution:** Ensure Docker containers are running:
  ```bash
  docker ps
  docker-compose -f zk-single-kafka-single.yml up -d
  ```

### Issue: MongoDB connection errors
- **Solution:** Verify MongoDB is running:
  ```bash
  # Check if MongoDB is running
  ps aux | grep mongod
  
  # Start MongoDB if not running
  brew services start mongodb-community  # macOS
  # or
  sudo systemctl start mongod  # Linux
  ```

### Issue: Model not found
- **Solution:** Ensure you're running scripts from the correct directory:
  - `consumer-pyspark.py` should be run from `Kafka-PySpark/` directory
  - Django dashboard should be run from `Django-Dashboard/` directory

### Issue: Port already in use
- **Solution:** If port 8000 is in use, specify a different port:
  ```bash
  python3 manage.py runserver 8001
  ```

## Stopping the Application

1. **Stop Django server:** Press `Ctrl+C` in the Django terminal
2. **Stop PySpark consumer:** Press `Ctrl+C` in the consumer terminal
3. **Stop Kafka producer:** Press `Ctrl+C` in the producer terminal
4. **Stop Kafka/Zookeeper:**
   ```bash
   docker-compose -f zk-single-kafka-single.yml down
   ```
5. **Stop MongoDB:**
   ```bash
   brew services stop mongodb-community  # macOS
   # or
   sudo systemctl stop mongod  # Linux
   ```

## Project Architecture Flow

1. **Producer** reads tweets from CSV → sends to Kafka topic `numtest`
2. **Consumer** (PySpark) reads from Kafka → processes with ML model → stores in MongoDB
3. **Django Dashboard** reads from MongoDB → displays real-time results

## Next Steps

- Monitor the dashboard to see real-time sentiment analysis
- Use the `/classify` endpoint to classify your own text
- Check MongoDB Compass to view the stored data directly

Happy analyzing! 🚀

