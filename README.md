# Big Data Project: Real-Time Twitter Sentiment Analysis Using Kafka, Spark (MLLib & Streaming), MongoDB and Django.

## Overview

This repository contains a Big Data project focused on real-time sentiment analysis of Twitter data (classification of tweets). The project leverages various technologies to collect, process, analyze, and visualize sentiment data from tweets in real-time.

## Project Architecture

The project is built using the following components:

- **Apache Kafka**: Used for real-time data ingestion from Twitter DataSet.
- **Spark Streaming**: Processes the streaming data from Kafka to perform sentiment analysis.
- **MongoDB**: Stores the processed sentiment data.
- **Django**: Serves as the web framework for building a real-time dashboard to visualize the sentiment analysis results.
- **chart.js** & **matplotlib** : for plotting.

- This is the project plan :
   ![project img](imgs/flow.png)

## Features

- **Real-time Data Ingestion**: Collects live tweets using Kafka from the Twitter DataSet.
- **Stream Processing**: Utilizes Spark Streaming to process and analyze the data in real-time.
- **Sentiment Analysis**: Classifies tweets into different sentiment categories (positive, negative, neutral) using natural language processing (NLP) techniques.
- **Data Storage**: Stores the sentiment analysis results in MongoDB for persistence.
- **Visualization**: Provides a real-time dashboard built with Django to visualize the sentiment trends and insights.

## Data description:

In This Project I'm using a Dataset (twitter_training.csv and twitter_validation.csv) to create pyspark Model and for create live tweets using Kafka. Each line of the "twitter_training.csv" learning database represents a Tweet, it contains over 74682 lines;

The data types of Features are:
- Tweet ID: int
- Entity: string
- Sentiment: string (Target)
- Tweet content: string

The validation database “twitter_validation.csv” contains 998 lines (Tweets) with the same features of “twitter_training.csv”.

This is the Data Source:
https://www.kaggle.com/datasets/jp797498e/twitter-entity-sentiment-analysis

## Repository Structure

- **Django-Dashboard** : this folder contains Dashboard Django Application
- **Kafka-PySpark** : this folder contains kafka provider and pyspark streaming (kafka consumer).
- **ML PySpark Model** : this folder contains the trained model with jupyter notebook and datasets.
- **docker-compose.yml** : Docker Compose configuration for running all services
- **zk-single-kafka-single.yml** : Legacy Kafka setup (used in manual setup)
- **DOCKER_SETUP.md** : Detailed Docker setup and troubleshooting guide
- **SETUP_GUIDE.md** : Manual setup guide
- **bigdataproject rapport** : a brief report about the project (in french).


## Getting Started

### Prerequisites

To run this project, you will need the following installed on your system:

- **Docker Desktop** (required for Docker setup)
- **Python 3.8+** (for manual setup)
- **Java 8 or 11** (required for PySpark)
- **MongoDB** (for manual setup, or use Docker)

### Quick Start with Docker (Recommended)

The easiest way to run this project is using Docker. All services are containerized and orchestrated with Docker Compose.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/drisskhattabi6/Real-Time-Twitter-Sentiment-Analysis.git
   cd Real-Time-Twitter-Sentiment-Analysis
   ```

2. **Start all services**:
   ```bash
   # Option 1: Use the quick start script
   ./docker-start.sh
   
   # Option 2: Manual start
   docker-compose up --build -d
   ```

3. **Create Kafka topic** (wait ~30 seconds for Kafka to be ready):
   ```bash
   docker exec kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
   ```

4. **Access the Dashboard**:
   - Open your browser to: http://localhost:8000
   - Text Classification: http://localhost:8000/classify

5. **Monitor services**:
   ```bash
   # View all logs
   docker-compose logs -f
   
   # View specific service logs
   docker-compose logs -f kafka-consumer
   docker-compose logs -f django-dashboard
   ```

6. **Check MongoDB data**:
   ```bash
   docker exec mongodb mongosh --eval "use bigdata_project; db.tweets.countDocuments()"
   ```

**Docker Services:**
- **Zookeeper** (port 2181) - Kafka coordination
- **Kafka** (ports 9092, 29092) - Message broker
- **MongoDB** (port 27017) - Database
- **Kafka Producer** - Sends tweets from CSV to Kafka
- **Kafka Consumer** - Processes tweets with ML model, stores in MongoDB
- **Django Dashboard** (port 8000) - Web interface

**Stop services:**
```bash
docker-compose down
```

For detailed Docker setup instructions, see [DOCKER_SETUP.md](DOCKER_SETUP.md).

### Manual Setup (Alternative)

If you prefer to run services manually without Docker:

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Kafka**:
   - Download and install Apache Kafka in docker using :
   ```bash
   docker-compose -f zk-single-kafka-single.yml up -d
   ```

3. **Set up MongoDB**:
   - Download and install MongoDB.
     - It is recommended to install also **MongoDBCompass** to visualize data and makes working with mongodb easier.
   - Start MongoDB:
     ```bash
     # macOS
     brew services start mongodb-community
     
     # Linux
     sudo systemctl start mongod
     ```

#### Running the Kafka and Spark Streaming application :

1. **Change the directory to the application**:
   ```bash
   cd Kafka-PySpark
   ```

2. **Create Kafka topic**:
   ```bash
   docker exec -it kafka1 kafka-topics --create --topic numtest --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
   docker exec -it kafka1 kafka-topics --describe --topic numtest --bootstrap-server localhost:9092
   ```

3. **Run kafka producer app** (Terminal 1):
   ```bash
   python producer-validation-tweets.py
   ```

4. **Run pyspark streaming (kafka consumer) app** (Terminal 2):
   ```bash
   python consumer-pyspark.py
   ```

![Running the Kafka and Spark Streaming application img](imgs/img6.png)

This is an img of the MongoDBCompass after Running the Kafka and Spark Streaming application :

![MongoDBCompass img](imgs/img4.png)

#### Running Django Dashboard application :

1. **Change the directory to the application**:
   ```bash
   cd Django-Dashboard
   ```

2. **Creating static folder**:
   ```bash
   python manage.py collectstatic
   ```

3. **Run the Django server**:
   ```bash
   python manage.py runserver
   ```

4. **Access the Dashboard**:
   Open your web browser and go to `http://127.0.0.1:8000` to view the real-time sentiment analysis dashboard.

![the Dashboard](imgs/img2.png)

![Running the Dashboard](imgs/img3.png)

## More informations : 

- Django Dashboard gets the data from MongoDB Database.
- The User can classify their own text at `http://127.0.0.1:8000/classify` (or `http://localhost:8000/classify` for Docker setup).
- In the Dashboard, there is a table containing tweets with labels.
- In the Dashboard, there are 3 statistics or plots : labels rates - pie plot - bar plot.

## Troubleshooting

### Docker Setup Issues

- **Containers won't start**: Ensure Docker Desktop has at least 4GB RAM allocated
- **Database appears empty**: Wait a few seconds for the consumer to process tweets, then refresh the dashboard
- **Kafka topic creation fails**: Wait 30-60 seconds after starting Kafka for it to be fully ready
- **Port conflicts**: Check if ports 8000, 9092, or 27017 are already in use

For more troubleshooting help, see [DOCKER_SETUP.md](DOCKER_SETUP.md) or [SETUP_GUIDE.md](SETUP_GUIDE.md).


## Team :

- Shivansh Singhania
- Kunal Punia
- Krishna Rastogi

---

SRM University AP

- Master: Principles of Big Data Management

---

- By following the above instructions, you should be able to set up and run the real-time Twitter sentiment analysis project on your local machine. Happy coding!

- Feel free to explore the project and customize it according to your requirements. If you encounter any issues or have any questions, don't hesitate to reach out!
