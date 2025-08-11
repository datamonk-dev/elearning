
---
**Read Polars Intoduction First.  Refer /03_data_engg/05_etl/01_data_preprocessing/01_polars.md**

**Mandatory finsh 03_data_engineering_end_to_end section project**

# Weather ETL with Polars + Delta Lake

###  Overview

In this project, you’ll recreate your hourly-to-daily weather ETL process—but this time using a **modern data engineering stack**:

* **Polars** for fast, expressive data transformations
* **Delta Lake** for versioned, fault-tolerant storage with ACID guarantees

This hands-on project similar to what we have done  walks you through:

* Saving hourly data table into csv format, that we had covered in 03_data_engineering_end_to_end section.
* Aggregating into daily and global summaries
* Storing and time-traveling through Delta Lake tables
* Evolving schemas and reading only relevant data (partitioning + pruning)
* Writing scalable, production-style ETL code

---

### Prerequisites

Install these packages first:

```bash
pip install polars deltalake
```

---

### Step 1: Load Hourly Weather Data

We assume you’ve already exported your SQLite `weather` table into a CSV:

```bash
sqlite3 weather.db
.mode csv
.headers on
.output hourly_weather.csv
SELECT * FROM weather;
.output stdout
```

Now let’s load this into Polars:

[Read More About read_csv in polars](https://docs.kanaries.net/topics/Polars/polars-read-csv)

[Polars datatypes](https://docs.pola.rs/api/python/stable/reference/datatypes.html)

```python
import polars as pl

df = pl.read_csv("hourly_weather.csv")

df = df.with_columns([
    pl.col("time").cast(pl.Utf8)
])

df = df.with_columns([
    pl.col("time").str.strptime(pl.Datetime, "%Y-%m-%d %H:%M").alias("timestamp"),
])

df = df.with_columns([
    pl.col("timestamp").dt.date().alias("day")
])
```
---

### Step 2: Aggregate Hourly → Daily

Group each city’s daily data:

Like how we perform the same process in our data eng. etl project using sql query similarly we are transforming the hourly data to daily data by aggregation.

```python
df_daily = (
    df
    .group_by(["location_name", "day"])
    .agg([
        pl.col("temperature").mean().round(2).alias("avg_temp"),
        pl.col("humidity").mean().round(2).alias("avg_humidity"),
        pl.count().alias("hourly_count")
    ])
)
```

This mimics your SQL logic—but now using Polars’ expressive, lazy-style transformations.

---

### Step 3: Save as Delta Table (Version 0)

> Note: Here, we're working with a CSV file, but Delta Lake has the ability to handle various file formats and convert them into Delta tables, which can then be used like regular tables for performing a wide range of operations.

Now convert to Pandas just for the write:

```python
from deltalake.writer import write_deltalake

write_deltalake(
    "/tmp/delta_weather_daily",
    df_daily
)
```

 You’ve created your first **Delta Lake table (version 0)**!

---

###  Step 4: Append More Data (Version 1+)

Let’s simulate new daily records:

```python

df_new = pl.DataFrame({
    "location_name": ["Mumbai"],
    "day": ["2025-05-18"],
    "avg_temp": [33.1],
    "avg_humidity": [70.2],
    "weather_summary": [{"Sunny": 20, "Cloudy": 4}],
    "hours_count": [24]
})

write_deltalake("/tmp/delta_weather_daily", df_new, mode="append")
```

You’ve now created **version 1** of the table. This is where **ACID transactions** and **versioning** start to shine.

---

###  Step 5: Time Travel with Polars

Want to see past versions of your data? No problem.

```python
# Latest version (v1)
print(pl.read_delta("/tmp/delta_weather_daily"))

# Previous version (v0)
print(pl.read_delta("/tmp/delta_weather_daily", version=0))
```

[Read "Time travel to different versions with Polars"](https://delta.io/blog/2022-12-22-reading-delta-lake-tables-polars-dataframe/)

This is the **power of time travel** — letting you rollback or audit your data over time.

---


### Step 6: Partitioning + Metadata-Based Pruning

Delta Lake uses **Parquet + metadata** for ultra-efficient reads.

Let’s say your dataset has millions of rows—Polars will:

* **Read only files relevant to your filter (partitioning)**,
* **Skip blocks of data within files using metadata (granules, pruning)**.

```python
# Only scan Mumbai records
df_mumbai = pl.read_delta("/tmp/delta_weather_daily").filter(
    pl.col("location_name") == "Mumbai"
)
print(df_mumbai)
```

[Read More](https://docs.pola.rs/api/python/dev/reference/api/polars.read_delta.html)

Behind the scenes, Delta uses **min/max stats** and **file-level metadata** to skip unnecessary reads. Somewhere like clickhouse working that you have already learnt.

---

### Step 7: Global City Weather

Let’s complete the pipeline with a final city-level aggregate:

```python
df_global = (
    pl.read_delta("/tmp/delta_weather_daily")
    .group_by("location_name")
    .agg([
        pl.col("avg_temp").mean().round(2).alias("global_avg_temp"),
        pl.col("avg_humidity").mean().round(2).alias("global_avg_humidity"),
        pl.len().alias("days_observed")
    ])
)

print(df_global)
```

This summary reflects all past and present data.

---

###  Try This Out!:

1. **Append multiple days** of data and observe version increases.
2. **Time travel** to version 0 to see original data.
3. **Filter by city or day** and observe blazing-fast performance.
4. **Overwrite the table**, then use `version=...` to compare before/after.

---

### Wrap-up: Why This Stack Rocks

**Polars + Delta Lake** gives you:

 Lightning-fast columnar query performance
 Full ACID guarantees with transactional writes
 Time travel + version history
 Schema evolution support
 Metadata-based pruning + partitioning
 Native support for Parquet and Arrow
 Ideal for reproducible, production-grade ETL pipelines

---

### Learn More

* [Polars Delta lake Guide](https://docs.pola.rs/api/python/dev/reference/index.html)
* [Delta Lake Concepts](https://delta.io/)
* [Delta Lake in Python](https://delta-io.github.io/delta-rs/python/usage.html)
* [Polars Official Docs](https://pola-rs.github.io/polars)

---

### Submission Guidelines

#### 1. GitHub Submission
- Create a subdirectory under the `datamonk-internship_projects` repository named `data_eng` on your GitHub account.
- Push all your **code files** or **notebooks** used for the exercise.
- Add a **README.md** (or markdown file) with:
  - Steps you followed for each task.
  - Observations on performance, time travel, and before/after comparisons.
- Push the **screenshots** showing:
  - Appending multiple days of data.
  - Time travel queries and results.
  - Filtering by city/day and the performance output.
  - Before/after overwrite comparison.
- Commit and push all files to your GitHub repository.

#### 2. Screenshot Submission (Errors)
- You can also upload the screenshot in the image upload section for review.


