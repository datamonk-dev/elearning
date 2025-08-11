
---

# **ClickHouse Project**

You have completed **three ClickHouse modules** — now it’s time to put your knowledge into practice.
This project combines all exercises with their **proof submission requirements** so you can complete and submit them simultaneously.

---

## **Module 1: Data Compression**

### **Exercise 1 — Create Two Tables: With and Without Codecs**

**What to Do:**

1. Create **two tables** with the same structure:

   * Table A — **with codecs**
   * Table B — **without codecs**
2. Insert **1 million rows** into each table.
3. Compare their sizes using `system.parts`.

**Proof to Submit:**

* Screenshot of:

  * `SHOW CREATE TABLE` for both tables (to verify codec usage).
  * Output of:

    ```sql
    SELECT table, sum(bytes)
    FROM system.parts
    WHERE table IN ('table_with_codec', 'table_without_codec')
    GROUP BY table;
    ```

    showing size difference.
  * Row counts from:

    ```sql
    SELECT count(*) FROM table_name;
    ```

---

### **Exercise 2 — Guess the Best Codec**

**What to Do:**

1. Pick a column type (e.g., `timestamp`, `float`, `string`).
2. Guess which codec will compress it best.
3. Create **test tables** with different codecs for that column.
4. Insert sample data.
5. Compare disk usage.

**Proof to Submit:**

* Short note (1–3 sentences) with **your guess** before testing.
* Screenshot of:

  * Table definitions (`SHOW CREATE TABLE`) showing codecs.
  * `system.parts` or `system.columns` output with size for each codec.

---

## **Module 2: Columnar Storage**

### **Exercise — Compare Row vs Column Query**

**What to Do:**

1. Load the **same dataset** into:

   * PostgreSQL
   * ClickHouse
2. Run the same analytical query on both.
3. Record execution time.

**Proof to Submit:**

* Screenshot of:

  * Row count in both databases (proves data is identical).
  * Execution time in PostgreSQL (`\timing` or `EXPLAIN ANALYZE`).
  * Execution time in ClickHouse (look for `elapsed` time).

---

## **Module 3: Why ClickHouse is Fast**

### **Exercise 3 — Test Isolated Inserts and Queries**

**What to Do:**

1. Create a table.
2. In one terminal, run a **Python script** to continuously insert rows.
3. In another terminal, run continuous `SELECT` queries.
4. Observe performance.

**Proof to Submit:**

* Screenshot showing:

  * Insert script running.
  * `SELECT` queries with row counts increasing while inserts happen.

---

### **Exercise 4 — Experiment with ReplacingMergeTree**

**What to Do:**

1. Create a table with `ReplacingMergeTree`.
2. Insert **duplicate rows** with different version values.
3. Run `OPTIMIZE TABLE … FINAL` to trigger merge.
4. Check that only latest versions remain.

**Proof to Submit:**

* Screenshot of:

  * Table definition (`SHOW CREATE TABLE`).
  * Rows before merge (`SELECT * FROM table ORDER BY id`).
  * Rows after merge showing deduplication.

---

### **Exercise 5 — Write a Vectorized Query**

**What to Do:**

1. Insert **1M+ numeric rows** into a table.
2. Run a large aggregation query (e.g., `SUM`, `AVG`).
3. Measure execution time.

**Proof to Submit:**

* Screenshot of:

  * Row count (`SELECT count(*)`).
  * Aggregation query execution time.

---

**Final Submission:**

- Create a subdirectory under the `datamonk-internship_projects` repository named `data_eng` on your GitHub account.

- Collect all screenshots, notes, and push into the github repo and attach the link and in case you face any error upload the error screenshot image in the image upload section.

---
