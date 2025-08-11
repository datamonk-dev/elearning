
---

# **DuckDB Sakila Advanced Analytics Challenge**

### **Overview**

You are a senior data analyst at **Sakila Cinemas HQ**. Management wants deep insights into film rentals, customers, and revenue patterns.

Your mission:

1. Build **complex analytical queries** on Sakila (joins, subqueries, aggregations).
2. Export the output to a CSV file.
3. Query that CSV again for more specific details — treating it as a new dataset for deeper analysis.

---

### Download Sakila SQLite Database

```bash
wget https://github.com/ivanceras/sakila/raw/master/sqlite-sakila-db/sakila.db -O sakila.db
```

---

### Start DuckDB Shell

```bash
duckdb
```

---

### Load the SQLite Extension

Inside DuckDB shell:

```sql
INSTALL sqlite_scanner;
LOAD sqlite_scanner;
```

---

### Attach the SQLite Sakila DB

```sql
ATTACH 'sakila.db' AS sakila (TYPE sqlite);
```

---

### View Available Tables

```sql
SHOW DATABASES;
USE Sakila;
SHOW TABLES;
```

You’ll see tables like:

```
actor, address, category, city, country, customer, film, film_actor, film_category, inventory, payment, rental, staff, store
```

---

## **Part 1 – Complex Queries on Sakila (Multi-Table Joins)**

**Dataset**: Sakila in CSV or Parquet form (tables: `film`, `actor`, `film_actor`, `inventory`, `rental`, `payment`, `customer`, `store`, `address`, `city`, `country`, `category`, `film_category`).


1. **Join Challenge – Rentals with Film & Customer Details**
   Query to produce:

   * Film title
   * Category name
   * Customer name (first + last)
   * Store city & country
   * Rental date
   * Total amount paid by that customer for this film

   **Requirements:**

   * Use at least **4 tables**.
   * Include a **subquery** that calculates customer’s total spend per film.

2. **Subquery Challenge – Top Revenue Customers per Country**

   * For each country, find the **top 3 customers** by total payment amount.
   * Show country, customer name, total payments.
   * Use a **correlated subquery** or **window function**.

3. **Export the Query Output**

   * Save your best join/subquery result as `sakila_insights.csv`:

     ```sql
     COPY (
       SELECT ...
     ) TO 'sakila_insights.csv' (HEADER, DELIMITER ',');
     ```

---

## **Part 2 – Querying the Exported CSV**

Now treat `sakila_insights.csv` as a **standalone dataset**.
The original database is “gone” — all you have is this file.

**Tasks:**

1. Load it directly in DuckDB without importing:

   ```python
   con.execute("SELECT * FROM 'sakila_insights.csv' LIMIT 10").df()
   ```

2. Run these queries:

   * Find the **top 5 films** by total revenue in this CSV.
   * Count **unique customers per category**.
   * Find all records for films in the "Action" category where total revenue is above the category average.

3. Create a **histogram-like aggregation**:

   * Group total revenue into buckets (e.g., `< $10`, `$10-$50`, `> $50`) and count how many customer-film pairs fall in each.

---

## **Deliverables**

* **SQL scripts** for all queries in Part 1 and Part 2.
* `sakila_insights.csv` file (exported from Part 1).
* Screenshots or notebook cells showing:

  * Query execution on Sakila
  * CSV querying in DuckDB
* Short write-up (1–2 paragraphs) on:

  * How the CSV approach changed your query logic
  * Benefits and limitations of working with CSVs in DuckDB

---

This structure forces the learner to:

* Master **multi-table joins** in a realistic schema.
* Use **subqueries/CTEs** for complex logic.
* Understand **DuckDB’s CSV querying power** without re-importing.

---

**Final Submission:**
- Create a subdirectory under the `datamonk-internship_projects` repository named `data_eng` on your GitHub account.

- Collect all screenshots, notes, and push into the github repo and attach the link and in case you face any error upload the error screenshot image in the image upload section.

---