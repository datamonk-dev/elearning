
---

## PostgreSQL Project: Hands-On Practice with Advanced Features, Query Performance, and Extensions

You’ve already learned the concepts — now it’s time to put them into action. This is your playground.
My job: give you **just enough direction** so you can figure things out on your own without feeling lost.

---

### **Section 1: Use What You Learned** (`01_data_types.md`)

Here’s what you’ll work on:

1. **Add a JSONB Column**

   * Pick an existing table (or create a new one if you want).
   * Add a column to store flexible data — for example, extra product specs, rental metadata, or miscellaneous user details.
   * Insert a few rows with different JSON structures.
   * Practice reading a **specific key** from your JSONB data.

2. **Use `citext` for Emails**

   * Enable the `citext` extension in your database.
   * Change (or create) an email column so that it ignores case sensitivity.
   * Try inserting emails like `Test@Example.com` and `test@example.com` — PostgreSQL should treat them as the same.

3. **Work with `hstore`**

   * Enable the `hstore` extension.
   * Create a column that stores **key-value pairs** (great for things like user preferences: `"theme"=>"dark", "language"=>"en"`).
   * Add entries for a few users and try retrieving a single value from the hstore column.

4. **Model Booking Windows with Range Types**

   * Create a table for something like hotel stays or event bookings.
   * Use a `daterange` or `tsrange` column to store start and end dates/times.
   * Query for all bookings that **overlap** with a given date range.

5. **Build a Materialized View for Analytics**

   * Take a **slow** join query (something involving 2–3 tables) and turn it into a materialized view.
   * Run the query before and after — you should see a speed boost.
   * Practice refreshing it to get updated results.

6. **Test Backups with `pg_dump`**

   * Use `pg_dump` to create a backup in a **custom format** (not plain text).
   * Create a brand new database and restore your backup into it.
   * Confirm everything looks the same.

**Pro Tip:** Keep a notepad of **what worked** and **what didn’t** — debugging is part of the learning.

---

### **Section 2: Scale and Speed** (`02_postgres_scale_and_speed.md`)

1. Import the provided `people_large.csv` into PostgreSQL.
   *(Hint: Use `\copy` in `psql` or any CSV import tool.)*

2. Run a few **GROUP BY** queries — for example, group by city, department, or any relevant column.

   * Write down how long each query takes.

3. Add indexes on the columns you grouped by.

   * Run the same queries again — check the new execution time.

4. Import another large dataset (`jobs_large.csv`) and perform a **join** with the first table.

   * Record how long it takes.

5. Use `EXPLAIN ANALYZE` to see **how PostgreSQL executes** your queries.

   * Compare the execution plan **before** and **after** indexing.

 **Pro Tip:** Try adding the `ANALYZE` keyword to refresh table statistics — see if it changes performance.

---

### **Section 3: Extensions in Action** (`03_extensions.md`)

Using the **Sakila sample database**:

1. **Fuzzy Search with `pg_trgm`**

   * Enable `pg_trgm`.
   * Pick a text-heavy column (like `film.title`).
   * Try finding results similar to “Jurrasic Pork” — even if the spelling is slightly off.

2. **Machine Learning Embeddings with `pgvector`**

   * Imagine you have a “user preferences” vector or a “film similarity” vector.
   * Store these as vectors and try a **nearest neighbor search**.

3. **Automation with `pg_cron`**

   * Enable `pg_cron`.
   * Schedule a task — for example, **delete expired rentals nightly**.

4. **Time-Series with TimescaleDB**

   * Enable TimescaleDB.
   * Convert a table with rental history into a **hypertable**.
   * Run a query grouping by week/month and see how efficient it becomes.

5. **Foreign Data Wrapper (FDW)**

   * Connect Sakila to another database (could be PostgreSQL, MySQL, or even an API via `multicorn`).
   * Think about what kind of data would make sense to join — maybe **user accounts** or **billing data**.

 **Pro Tip:** Most extensions require `CREATE EXTENSION` — if you get a “not found” error, check if it’s installed in your PostgreSQL instance.

---

## **Proof Submission Requirements**

### **Section 1: Use What You Learned**

1. **JSONB Column**

   * Screenshot of `\d <table_name>` showing the JSONB column exists.
   * `SELECT` output showing JSONB data inserted and queried.

2. **citext for Emails**

   * Screenshot of `\d` output showing `citext` type for email column.
   * `SELECT` result proving case-insensitive duplicate handling (e.g., both `Test@Example.com` and `test@example.com` returning as one unique email).

3. **hstore Key-Value Storage**

   * Screenshot of `\dx` showing `hstore` extension is enabled.
   * Query output selecting a specific key from an `hstore` column.

4. **Range Types**

   * Table schema screenshot showing a `daterange` or `tsrange` column.
   * Query output showing bookings filtered by overlap.

5. **Materialized View**

   * Screenshot of `\dv+` listing the materialized view.
   * Query output before and after `REFRESH MATERIALIZED VIEW`.

6. **Backups with `pg_dump`**

   * The actual `.dump` or `.backup` file (small dataset is fine).
   * Screenshot of restored DB schema and sample query results in a fresh DB.

---

### **Section 2: Scale & Speed**

1. **Import Large CSVs**

   * Screenshot showing `COPY` command completion time.
   * Row count from `SELECT COUNT(*)` proving the data loaded.

2. **Index Performance**

   * `EXPLAIN ANALYZE` screenshot before and after indexing (clearly showing reduced execution time).

3. **Join Query Performance**

   * Query output + `EXPLAIN ANALYZE` screenshot with join execution plan.

---

### **Section 3: Extensions**

1. **pg\_trgm Fuzzy Search**

   * Screenshot of `\dx` showing `pg_trgm` enabled.
   * Query output showing search results ranked by similarity.

2. **pgvector Example**

   * Screenshot of table schema with `vector` column type.
   * Insert & simple cosine distance query output.

3. **pg\_cron Job**

   * Screenshot of cron job listing in `cron.job` table.

4. **TimescaleDB**

   * Screenshot of `\dx` showing TimescaleDB enabled.
   * Query output showing a time-series aggregation.

5. **FDW Connection**

   * Screenshot of `\dew+` listing the foreign server.
   * Query output pulling data from remote DB.

---

### **General Submission Rule**

* All screenshots must include the **current date/time** in the terminal prompt to prevent reusing old results.
* Queries must be **fully visible** (no cropped screenshots).
* For any file outputs (like backups), students must **compress and submit them** alongside screenshots.

**Final Submission:**

- Create a subdirectory under the `datamonk-internship_projects` repository named `data_eng` on your GitHub account.

- Collect all screenshots, notes, and push into the github repo and attach the link and in case you face any error upload the error screenshot image in the image upload section.

---
