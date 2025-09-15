
---

#  Build Your First ETL Pipeline in Python: Indian Weather Edition

So lets build your **very first ETL pipeline**—a system that fetches live weather data, processes it into insights, and prepares it for visualizations.

This isn't just a code exercise—it's a real-world project that introduces you to key concepts in **data engineering**, **Python programming**, **SQL transformations**, and **data visualization**.

Let’s start with your guidebook: the project structure.

---

###  Project Structure Overview

```
.
├── main.py               # Orchestrates the ETL process
├── create_tables.py      # Creates all database tables
├── weather_utils.py      # Extracts weather data via API
├── hourly_weather.py     # Saves hourly records into database
├── daily_weather.py      # Aggregates hourly to daily
├── global_weather.py     # Aggregates daily to city-wide averages
├── india_cities.csv      # List of cities to process
└── data.db               # SQLite database file
```

Now let’s go step by step.

---

### 1. `main.py` – The Orchestrator

This will be your **main driver script**. It will reads your list of cities, initializes the database, and controls the ETL flow by the functions. So, create functions that will call different scripts to perform differernt operations.

What happens here:

* Calls `create_table()` to set up your database
* Loads the list of cities from `india_cities.csv` by just itreating over the city column in the csv file you can pass the city name for your further process.
  (download the csv file from here ~~ [indian_cities.csv](https://worldpopulationreview.com/cities/india?utm_source=chatgpt.com))
* For each city, it:

  1. Extracts hourly weather (`weather_utils.py`)
  2. Transforms it into a daily summary (`daily_weather.py`)
  3. Transforms it further into long-term city stats (`global_weather.py`)
* These steps are functions in your script that calls another function in different file and you have to call them in sequence. Segregate the files and import them in here for modularisation.

This is your **workflow engine**, done in plain Python.

**What You Learn Here**:

* How to use helper modules
* How to handle CLI arguments (`sys.argv`)
* The basics of data orchestration

---

### 2. `create_tables.py` – Creating Your Database Schema

Before storing any data, we need tables!
This file does exactly that—it creates three SQLite tables if they don’t already exist:

1. **weather** – Raw hourly weather data
2. **daily_weather** – Aggregated per-day summaries
3. **global_weather** – Long-term weather averages by city

The `sqlite3` library makes it easy to work with databases from Python.

 **Learn more about SQLite with Python**:
 [SQLite Tutorial for Beginners (TutorialsPoint)](https://www.tutorialspoint.com/sqlite/sqlite_python.htm)

---

### 3. `weather_utils.py` – The Extractor

Here we implement the **Extract** step of ETL. This script connects to [WeatherAPI](https://www.weatherapi.com/docs/) to fetch **hourly weather data** for a given city and date.

What it handles:

* Validating the date (no future dates!)
* Building the API request
* Reading API keys from `.env` (make one for yourself on the weatherapi website given above, and add that into .env file)
* Filtering “future” hourly records for specific date
* Passing data to `insert_weather_data()` for storage

**Want to learn about Python API calls?**
[Python Requests Crash Course (Real Python)](https://realpython.com/python-requests/)

---

###  4. `hourly_weather.py` – Storing the Raw Data

Once we get weather data, this script takes over to **save each hourly record** in the `weather` table.

Each record includes:

* Temperature, humidity, and weather condition
* Time, location, latitude, longitude
* Local time and region info

**Make sure that you only fetch these from the API and store them in the database:**
**['date', 'time', 'temperature', 'condition', 'humidity', 'location_name', 'region', 'country', 'latitude', 'longitude', 'local_time']**

It uses `INSERT OR IGNORE` to prevent duplicate entries.

 [How to use INSERT OR IGNORE in SQLite](https://www.sqlitetutorial.net/sqlite-insert/)

---

### 5. `daily_weather.py` – Daily Transformation

Now we’re entering the **T (Transform)** part of ETL. You have hourly data of cities of specific date now transform it using sqlite3 query. Aggregate the average and insert the average
of one specific day into the daily_weather table.

This script:

* Takes the stored hourly data from `weather`
* Groups by `location_name` and `date`
* Calculates:

  * `MAX(temperature)` as max temp
  * `MIN(temperature)` as min temp
  * `AVG(humidity)` as average humidity

And then saves it to the `daily_weather` table.

**This is your first big transformation!** You’ve turned granular data into meaningful insights.

---

### 6. `global_weather.py` – Long-Term City Insights

This script performs **a second transformation** on the `daily_weather` table, will take the entries from daily_weather table and aggregate the average of multiple cities on different
days and store them in the global_weather table.

* Groups by `location_name`
* Computes average of:

  * `max_temp`
  * `min_temp`
  * `avg_humidity`

Then saves the results to the `global_weather` table using **UPSERT** (`ON CONFLICT DO UPDATE`)—a smart way to keep long-term data fresh.

 **Learn about SQL UPSERTs in SQLite**:
 [SQLite INSERT ON CONFLICT](https://www.sqlite.org/lang_conflict.html)

---

### 7. Load: Visualizing the Insights

At this point, you’ve:

* **Extracted** real-world weather data
* **Transformed** it into daily and global insights
* **Stored** it in a SQLite database

Now comes the fun part—**turning those insights into visuals** using `matplotlib`!

 **New to matplotlib?**
 [Matplotlib Beginner Guide (Real Python)](https://realpython.com/python-matplotlib-guide/)

---

### Stakeholder Questions: Insightful Visualizations

We’re going to answer questions that real-world teams (like product managers or analysts) might ask.

Here are **8 questions**— 4 we’ll guide you through, and 4 you’ll try yourself!

---

### These 4 Are Solved in the Notebook

1. **Top 10 most humid cities on average**
2. **Delhi’s temperature trend over the last 7 days**
3. **Most common weather conditions across all cities**
4. **Avg Max Temperature in Major Indian Metros**

📘 Explore the code and outputs in this notebook: [visualization.ipynb](https://github.com/aryansamaria/dataset/blob/main/visualization.ipynb)


---

### Try These 4 on Your Own

5. **"How has the temperature changed in Bhopal over the last 5 days?"**
   → Plot a line chart using daily max temperatures to show the trend clearly.
6. **"Which of these 4 cities had the highest average humidity last week?"**
   → Use a bar chart to compare humidity values across the cities.
7. **"Can you show me both the daytime and nighttime temperatures for Jaipur over 3 days?"**
   → Plot two lines (max and min temps) on the same chart with proper labels.
8. **"What’s the overall weather condition distribution for Chennai this month?"**
   → Create a pie chart using the frequency of weather conditions (e.g., Sunny, Rainy, Cloudy).


Use `matplotlib` to explore these and see what patterns you uncover. You can even build a dashboard!

### Wrapping Up

Here’s what you learned:

* How to **connect Python to APIs** and databases
* How to **design and manage transformations** using SQL
* How to **orchestrate multi-step workflows**
* How to **visualize insights** and answer real-world questions

You're now equipped to explore tools like Apache Airflow, Spark, and Dagster with confidence. But remember—it’s this foundational understanding that will make everything else *click* later.

Keep building, keep asking questions, and keep experimenting.

---



### Submission guidelines

1. **GitHub Submission:**
  - Create a subdirectory under the `datamonk-internship_projects` named `data_eng` on your GitHub account.
  - Push your code files.
  - Add your markdown or text files containing your answers to the appropriate subdirectory with the project name.
  - Push the screenshots including the logs of insertion of data and sql all three table screenshot with some data .
  - And Push all these to your GitHub repository.

2. **Screenshot Submission:**
  - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.