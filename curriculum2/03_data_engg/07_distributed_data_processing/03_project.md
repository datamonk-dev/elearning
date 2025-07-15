# Build Your First Real-Time Data Streaming Pipeline: Spark + Kafka Edition

Welcome to your **first real-time data streaming project**—a system that continuously fetches live weather data, streams it through Apache Kafka, and processes it using Apache Spark for real-time insights.

This isn't just a coding exercise—it's a **production-ready project** that introduces you to key concepts in **distributed systems**, **real-time data processing**, **message queues**, and **stream analytics**.

Let's start with your roadmap: understanding the architecture and building it step by step.

---

### Project Architecture Overview

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Weather API   │───▶│ Python Producer │───▶│     Kafka       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              ▲                         │
                              │                         ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │ Timer (2 min)   │    │ Spark Consumer  │
                       └─────────────────┘    └─────────────────┘
```

### What Each Component Does:

* **Weather API**: OpenWeatherMap provides real-time weather data
* **Python Producer**: Your data collector that fetches API data every 2 minutes
* **Apache Kafka**: The message broker that handles high-throughput data streaming
* **Apache Spark**: The processing engine that analyzes streaming data in real-time
* **Timer**: Scheduler that triggers data collection automatically

---

### Project Structure Overview

```
weather-streaming-pipeline/
├── main.py                     # Orchestrates the entire pipeline
├── setup_environment.py        # Sets up Kafka topics and Spark config
├── producer/
│   ├── weather_producer.py     # Fetches data from API and sends to Kafka
│   └── data_models.py          # Data structures for weather data
├── consumer/
│   ├── spark_consumer.py       # Processes streaming data from Kafka
│   └── analytics.py            # Real-time analytics and transformations
├── config/
│   └── .env                    # Environment variables (API keys, servers)
├── output/
    └── processed_data/         # Where processed results are stored

```

Now let's go step by step.

---

### Prerequisites
**System Requirements**

- Java 8 or 11 (required for Kafka and Spark)
- Python 3.11+
- At least 4GB RAM
- 10GB free disk space

**API Setup**

- 1.Register at OpenWeatherMap
- 2.Get your free API key
- 3.Note: Free tier allows 1000 calls/day

### 1. `main.py` – The Orchestrator

This will be your **main driver script**. It will initialize the environment, start the producer, and launch the Spark consumer. So, create functions that will call different scripts to perform different operations.

What happens here:

* Calls `setup_environment()` to configure Kafka topics and Spark settings
* Starts the weather producer in a separate thread
* Initializes the Spark streaming consumer
* For the pipeline, it:
  1. Extracts real-time weather data (`weather_producer.py`)
  2. Streams it through Kafka message queue
  3. Processes it with Spark for real-time analytics (`spark_consumer.py`)

These steps are functions in your script that calls another function in different files and you have to call them in sequence. Segregate the files and import them in here for modularisation.

This is your **workflow engine**, done in plain Python.

**What You Learn Here**:
* How to orchestrate distributed systems
* How to handle concurrent processes
* The basics of real-time data orchestration

---

### 2. `setup_environment.py` – Setting Up Your Infrastructure

Before streaming any data, we need to set up Kafka and Spark!
This file does exactly that—it creates Kafka topics and configures Spark settings if they don't already exist.

What it handles:
* Creating Kafka topics with proper partitioning
* Configuring Spark session with Kafka integration
* Setting up checkpoint directories for fault tolerance
* Validating environment variables and connections

The `kafka-python` and `pyspark` libraries make it easy to work with these distributed systems.

**Learn more about Kafka Setup**:
[Apache Kafka Quickstart Guide](https://kafka.apache.org/quickstart)

---

### 3. `producer/weather_producer.py` – The Real-time Extractor

Here we implement the **streaming data extraction**. This script connects to [OpenWeatherMap API](https://openweathermap.org/api) to fetch **real-time weather data** for multiple cities and streams it to Kafka.

What it handles:

* Connecting to weather APIs with proper error handling
* Implementing scheduled data collection (every 2 minutes)
* Building Kafka producer with proper serialization
* Reading API keys from `.env` (get your free API key from OpenWeatherMap)
* Sending structured data to Kafka topics with city-based partitioning

**Want to learn about Kafka Producers?**
[Kafka Producer API Documentation](https://kafka.apache.org/documentation/#producerapi)

---

### 4. `consumer/spark_consumer.py` – Processing Streaming Data

Once we get streaming weather data, this script takes over to **process each record in real-time** using Spark Structured Streaming.

What it handles:

* Connecting to Kafka topics as a streaming source
* Parsing JSON messages from Kafka
* Applying real-time transformations (temperature conversions, categorization)
* Creating windowed aggregations for analytics
* Handling late data with watermarking

**Make sure that you process these fields from the stream:**
**['timestamp', 'city', 'country', 'temperature', 'feels_like', 'humidity', 'pressure', 'description', 'wind_speed', 'wind_direction', 'cloudiness', 'visibility', 'latitude', 'longitude']**

It uses Spark's structured streaming to handle fault tolerance and exactly-once processing.

**Learn about Spark Structured Streaming**:
[Structured Streaming Programming Guide](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html)

---

### 5. `consumer/analytics.py` – Real-time Transformations

Now we're entering the **real-time analytics** part of the pipeline. This script processes the streaming data from Kafka and applies various transformations and aggregations.

This script:

* Takes the streaming data from Kafka
* Groups by time windows and location
* Calculates:
  * `AVG(temperature)` as average temp
  * `MAX(temperature)` as max temp
  * `MIN(temperature)` as min temp
  * `AVG(humidity)` as average humidity
  * Moving averages and trend analysis

And then outputs the results to multiple sinks (console, files, databases).

**This is your first real-time transformation!** You've turned streaming data into live insights.

---

### Wrapping Up

Here's what you learned:

* How to **build distributed streaming systems** with Kafka and Spark
* How to **process real-time data** with windowed operations
* How to **orchestrate streaming workflows** with proper error handling
* How to **analyze live data** and generate real-time insights

You're now equipped to explore advanced streaming tools like Apache Flink, Kafka Streams, and real-time ML with confidence. But remember—it's this foundational understanding that will make everything else *click* later.

Keep building, keep streaming, and keep experimenting.

---


### Submission guidelines

1. **GitHub Submission:**
  - In the subdirectory under the `datamonk-internship_projects` named `python_backend` on your GitHub account.
  - Push your code files including the main file and its dependenices .py file.\
  - Also push the screenshots showing the batch table on the console output. 


2. **Screenshot Submission:**
  - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.