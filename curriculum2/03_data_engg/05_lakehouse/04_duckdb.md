
---

#  DuckDB in Action: Your First In-Memory Analytics Pipeline

So, Now that you understand how DuckDB works under the hood—columnar storage, vectorized execution, and in-memory processing—it’s time to put it all into practice.

This session will walk you through querying local CSVs and large public S3-hosted Parquet files. You’ll feel the difference in performance and see why DuckDB is becoming a go-to for modern data engineers.

---

##  Setup (Python or CLI)

You can use either the DuckDB CLI or the Python API. Both give the same performance.

### Install DuckDB

**Python:**

```bash
pip install duckdb
```

**DuckDB CLI (recommended for CSV + S3 experimentation):**

[Download CLI → DuckDB Releases](https://duckdb.org/docs/installation/?version=stable&environment=cli&platform=linux&download_method=direct&architecture=x86_64)

---

## Dataset 1: Local CSV – Customers

🔗 **[Download customers.csv (raw link)](https://github.com/datablist/sample-csv-files?tab=readme-ov-file)**

Put the file in your project folder and fire up DuckDB.

---

## Step 1: Querying a Local CSV (No Database Setup!)

### Open DuckDB CLI or run in Python:

```sql
SELECT country, COUNT(*) AS total_customers
FROM read_csv_auto('customers.csv')
GROUP BY country
ORDER BY total_customers DESC;
```

> Notice: No need to create a table, define a schema, or import anything into a database.

Try this one too:

```sql
SELECT email, LENGTH(email) AS len
FROM read_csv_auto('customers.csv')
ORDER BY len DESC
LIMIT 5;
```

### What’s Happening Under the Hood?

DuckDB:

* Automatically detects the schema
* Reads only the `email` and `country` columns (not full rows)
* Loads data in **compressed, columnar format** into memory
* Executes the query using **vectorized operations**

> Result: It’s fast. Even on a modest laptop. Try the same CSV in pandas or PostgreSQL and compare memory and time.

---

## Step 2: Querying a Public S3 Dataset – NYC Taxi

Now let’s scale up. You’ll query a real dataset hosted on Amazon S3—without downloading it!

### Enable HTTP and S3 Access

```sql
INSTALL httpfs;
LOAD httpfs;
```

### Query the Parquet file directly:

```sql
SELECT passenger_count, COUNT(*) AS total_trips
FROM read_parquet('s3://us-prd-motherduck-open-datasets/nyc_taxi/parquet/yellow_cab_nyc_2022_11.parquet')
GROUP BY passenger_count
ORDER BY passenger_count;
```

> That’s a multi-GB Parquet file sitting on S3. DuckDB is scanning only two columns—and doing it with vectorized, parallel processing.

Try this one too:

```sql
SELECT payment_type, AVG(total_amount) AS avg_fare
FROM read_parquet('s3://us-prd-motherduck-open-datasets/nyc_taxi/parquet/yellow_cab_nyc_2022_11.parquet')
GROUP BY payment_type;
```

> In PostgreSQL, this would take minutes and require import into a table. Here, it’s just pure SQL magic.

---

## Step 3: Export Results (Build a Pipeline)

Let’s say your manager wants these insights saved as Parquet. Easy.

```sql
COPY (
  SELECT passenger_count, COUNT(*) AS total_trips
  FROM read_parquet('s3://us-prd-motherduck-open-datasets/nyc_taxi/parquet/yellow_cab_nyc_2022_11.parquet')
  GROUP BY passenger_count
) TO 'passenger_summary.parquet' (FORMAT PARQUET);
```

Now you’ve got:

* A **zero-ETL pipeline**
* From **cloud-hosted data**
* To **clean output**—ready for dashboards or ML models

All local. All in-memory. All lightning-fast.

---

## Try This Out! \:test\_tube:

Here’s your challenge lab:

1. **File Comparison Test**
   Load `customers.csv` in both DuckDB and postgres. Query the top 5 email domains. Time the queries. Compare RAM usage if you can.

2. **NYC Fare Exploration**
   Find the **average fare per passenger count**. Which group pays the most?

3. **Tip Ratio Calculation**
   Add a column: `tip_ratio = tip_amount / fare_amount`. Group by payment\_type and average it.

4. **Export to Parquet**
   Export your result as a Parquet file and reopen it using `read_parquet()` to verify.

5. **Pitch to a Recruiter**
   Write one paragraph explaining why DuckDB is useful for data engineers. Flex that you’ve queried S3 files without download.

---

## Developer Tips

* Use `read_csv_auto()` for schema detection. It’s smart enough for 99% of files.
* Use `LIMIT` and `DESCRIBE` when exploring large remote datasets.
* DuckDB reads from HTTP too—great for quick public dataset experiments.

---

##  Final Reflection: You’ve Built a Lightweight Analytics Engine

 You didn’t spin up a server
 You didn’t pre-clean or import data
 You didn’t wait minutes for joins and loads

Instead, you:

* Ran in-memory queries on CSV and S3
* Used columnar, vectorized processing like a pro
* Exported results in modern data formats (Parquet)

>  You just created a **portfolio-worthy analytics project**—and learned the internals too. You’re now fluent in *the SQLite of Analytics*, DuckDB.

---
