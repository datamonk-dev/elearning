
---

### Goal: Query a Parquet file directly—no need to load it into a database first!

---

## Ride Through the City’s Data

You’ll work with real data collected from NYC taxis—every trip’s date, distance, fare, and more. It's a massive dataset used by researchers, data scientists, and public policy experts.

The best part?
**You don’t even need to import it. ClickHouse can read the Parquet file directly!**

---

## Step 1: Install ClickHouse (Takes 2 Minutes)

ClickHouse runs beautifully on macOS, Linux, or inside Docker. Use the **official guide below** based on your setup:

 [ClickHouse Quick Start – Official Docs](https://clickhouse.com/docs/getting-started/quick-start/oss)

Once it's installed, run this to check:

```bash
clickhouse-client
```

You should see a prompt like:

```sql
:) SELECT 1;
```

If you see `1`, you're good to go!

---

## Step 2: Get the Data

Download a sample NYC Yellow Taxi dataset in **Parquet** format from:

 [NYC Taxi Data - GitHub (Parquet files)](https://github.com/DataTalksClub/nyc-tlc-data)

You can use this file for practice:

```bash
yellow_tripdata_2021-01.parquet
```

Move this file into ClickHouse's `user_files` directory.
This is the special folder where ClickHouse allows direct access to files for reading.

>  By default, ClickHouse only allows reading from inside this folder for security reasons.

---

##  Step 3: Your First Query — No Table Needed!

Now you’re ready to query!

Open your ClickHouse client (either via Docker, CLI, or Web UI) and run:

```sql
SELECT *
FROM file('yellow_tripdata_2021-01.parquet')
LIMIT 10;
```

And just like that—you’re reading a Parquet file as if it were a SQL table!

---

##  How Is This Different from PostgreSQL or SQLite?

Let’s quickly compare how other tools would do this:

| Tool           | Parquet File Access?        | Notes                                                   |
| -------------- | --------------------------- | ------------------------------------------------------- |
| **PostgreSQL** |  Not supported natively     | You need extra tools like `parquet_fdw` or external ETL |
| **SQLite**     |  No Parquet support         | It’s built for local, row-based data                    |
| **DuckDB**     |  Supports Parquet directly  | Similar to ClickHouse—but designed for local notebooks  |
| **ClickHouse** |  Reads Parquet directly     | Reads column-by-column, super fast                      |

**Want to explore more?**
[ClickHouse Docs – Reading Files Directly](https://clickhouse.com/docs/en/sql-reference/table-functions/file/)
[DuckDB vs ClickHouse (HN thread)](https://news.ycombinator.com/item?id=37265489)

---

##  Let’s Try Some Simple Queries

Here are a few beginner-friendly queries you can try:

### 1. Count Total Trips

```sql
SELECT count()
FROM file('yellow_tripdata_2021-01.parquet');
```

### 2. Find the Average Fare Amount

```sql
SELECT avg(fare_amount)
FROM file('yellow_tripdata_2021-01.parquet');
```

### 3. Find Most Common Payment Types

```sql
SELECT payment_type, count() AS trips
FROM file('yellow_tripdata_2021-01.parquet')
GROUP BY payment_type
ORDER BY trips DESC;
```

>  Note: You don't need to create a table—ClickHouse treats files as if they were temporary read-only tables!

---

##  Column Power: Select Only What You Need

Want to save time and memory? Only select the columns you care about:

```sql
SELECT tpep_pickup_datetime, fare_amount
FROM file('yellow_tripdata_2021-01.parquet')
LIMIT 5;
```

 **Why is this fast in ClickHouse?**
Because it only reads the `tpep_pickup_datetime` and `fare_amount` columns from disk—nothing else!

---

##  Pro Tip: File Format Detection

ClickHouse **auto-detects the file format** from the extension (like `.parquet`). But if you want to be explicit, you can specify it:

```sql
SELECT *
FROM file('yellow_tripdata_2021-01.parquet', Parquet);
```

You can also use CSV, TSV, JSON, and others!

 [All supported file formats – ClickHouse Docs](https://clickhouse.com/docs/en/interfaces/formats)

---

##  Try This Out!:

Ready to explore on your own? Here are a few practice tasks:

1. **Top Drop-off Locations**

2. **Trips with No Passengers (possible data issue?)**

3. **Find Longest Trips by Distance**

4. **Calculate Avg Fare by Passenger Count**

5. **Estimate Total Revenue for the Month**

---