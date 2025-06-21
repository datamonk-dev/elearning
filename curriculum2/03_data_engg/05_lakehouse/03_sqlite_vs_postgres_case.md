
---

# SQLite vs. PostgreSQL: A Real-World Warm-Up — *The Case of the Growing Store*

Welcome, **Junior Data Analyst**. You’ve just joined *MartMonitor*, a small but ambitious retail chain. Your first task? Build a basic dashboard to track customer and sales data. Nothing too fancy—just enough to get some insights flowing.

But here’s the twist: you get to choose the database engine.

There are two contenders on the table:

* **SQLite** – lightweight, fast, and lives in a file.
* **PostgreSQL** – robust, secure, and built for growth.

At first glance, they both seem capable. But as you’ll soon find out, the real difference only reveals itself when your store starts to grow.

Let’s dive in. You’ll try both, learn how they behave under pressure, and ultimately make a recommendation backed by real evidence.

---

## Mission Brief

You’re starting with a single CSV file of customer data—just over 10,000 rows. Seems manageable, right?

Your goals:

1. Load the data into a database
2. Run some queries to analyze what’s happening
3. Scale it up with a larger dataset
4. Reflect on which tool fits the long-term vision

We’ll begin with SQLite, the trusty little workhorse.

---

## Act I: Quick Start with SQLite

> *"Here’s the customers CSV. Let’s just get something working."*

Alright—this is your MVP moment (Minimum Viable Product). The goal isn’t perfection, it’s *progress*. Let’s see how SQLite handles the job.

### Tools You'll Use

You can use either the SQLite CLI or Python’s built-in `sqlite3` module. For now, let’s stick with the CLI for simplicity.

You’ll need the dataset: `customers.csv` (around 10,000 rows). Download it from the [sample dataset repository](https://github.com/datablist/sample-csv-files?tab=readme-ov-file#customer-schema).

---

### Step 1: Load the Data

Open a terminal and run:

```bash
sqlite3 customers.db
```

This creates a new SQLite database file right in your current folder.

Now, create the table:

```sql
CREATE TABLE customers (
    idx INTEGER,
    customer_id TEXT,
    first_name TEXT,
    last_name TEXT,
    company TEXT,
    city TEXT,
    country TEXT,
    phone_1 TEXT,
    phone_2 TEXT,
    email TEXT,
    subscription_date TEXT,
    website TEXT
);
.mode csv
.import customers.csv customers
```

Boom. Your data’s in.

> If this worked without a hitch—congrats! You just loaded your first production-style dataset into a database.

---

### Step 2: Run Some Queries

Let’s poke around.

```sql
-- Total records
SELECT COUNT(*) FROM customers;

-- Top 5 countries by customer count
SELECT country, COUNT(*)
FROM customers
GROUP BY country
ORDER BY COUNT(*) DESC
LIMIT 5;
```

It’s quick, snappy, and simple. SQLite is doing its job well.

But let’s be honest: this is still a tiny slice of the full picture.

---

## Act II: The Growth Challenge

> *"Here’s the regional file—100,000 customers across multiple stores."*

Suddenly, things feel… heavier. You're working with a much bigger dataset now. You try the same workflow, expecting similar results. But things shift.

### What You’ll Notice

* **Performance starts to lag.** Importing large data using row-by-row inserts (especially via Python) feels painfully slow.
* **Write locks happen.** Try updating data from multiple scripts or sessions, and you'll get an error: `database is locked`.
* **No multi-user support.** Only one write at a time? That’s not going to fly in a real-world team setup.

---

### Real-World Test: Try This Yourself

Open **two terminals** and connect to the same `customers.db`.

Try inserting data or updating a record from both.

What happens?

```bash
sqlite3 customers.db
```

Write something in each—maybe an `INSERT` or an `UPDATE`.

You’ll likely run into:

```
database is locked
```

SQLite isn’t mad—it’s just honest. It was designed for simplicity, not team-based concurrency.

This is a perfect real-world moment: you hit your first scaling wall.

---

## Act III: Enter PostgreSQL

At this point, the CTO steps in:

> *“We’re opening 10 new stores next month. Let’s move to PostgreSQL—we need something more scalable.”*

Now you’re playing in the big leagues.

### Setup PostgreSQL

From your terminal:

```bash
createdb customers_pg
psql customers_pg
```

Inside the PostgreSQL shell, create your table:

```sql
CREATE TABLE customers (
    idx INTEGER,
    customer_id TEXT,
    first_name TEXT,
    last_name TEXT,
    company TEXT,
    city TEXT,
    country TEXT,
    phone_1 TEXT,
    phone_2 TEXT,
    email TEXT,
    subscription_date TEXT,
    website TEXT
);
```

### Load the Data (Fast!)

```sql
COPY customers FROM '/path/to/customers.csv' DELIMITER ',' CSV HEADER;
```

Much faster, right?

This is one of PostgreSQL’s superpowers: it handles large imports like a champ.

---

### Let’s Query

```sql
-- Country-wise customer count
SELECT country, COUNT(*)
FROM customers
GROUP BY country
ORDER BY COUNT(*) DESC;

-- Most recent signups
SELECT first_name, last_name, subscription_date
FROM customers
ORDER BY subscription_date DESC
LIMIT 10;
```

The same queries feel sharper, even under load. And guess what? You can run them from multiple clients at the same time—without locking.

PostgreSQL is built for this.

---

## What’s Actually Different?

Let’s unpack the contrast with a developer’s eye.

| Feature        | SQLite          | PostgreSQL                                 |
| -------------- | --------------- | ------------------------------------------ |
| Setup          | Just a file     | Server-based (can run locally or in cloud) |
| Multi-user     | Single writer   | Supports multiple users + roles            |
| Writes         | Blocking        | Non-blocking                               |
| Access Control | None            | Role-based with fine-grained grants        |
| Performance    | Slows at scale  | Built for scale                            |

PostgreSQL isn’t just faster—it’s designed for teamwork, scaling, and long-term data integrity.

---

## Final Reflection: When Would You Choose What?

| Scenario              | Recommended DB |
| --------------------- | -------------- |
| Offline mobile app    | SQLite         |
| Desktop CRM           | SQLite         |
| Shared team dashboard | PostgreSQL     |
| BI tool, reporting    | PostgreSQL     |
| Startup-scale product | PostgreSQL     |

Both tools have their place. But as your data grows, your tools must grow with it.

---

## Try This

Let’s reinforce what you’ve learned:

1. **Speed Test**: Load `customers.csv` into both SQLite and PostgreSQL. Time the import and run 2–3 queries. Which is faster?
2. **Explore**: Query the top 3 countries with the most customers.
3. **Data Trends**: How many customers signed up each year? Group by `subscription_date`.
4. **Email Domain Insight**: Count how many emails use Gmail, Yahoo, etc.
5. **Missing Data Check**: Find rows missing a `company` or secondary phone number.
6. **Multi-user Simulation**: Try concurrent reads and writes in PostgreSQL. Try the same in SQLite. Compare.
7. **Cost Justification Memo**: Write a short note to your imaginary manager explaining why PostgreSQL’s cost is worth it for the team dashboard.
8. **Validation Practice**: Add a `CHECK` constraint to validate email format in PostgreSQL.
9. **Performance Log**: Record and compare query speeds in both tools for different queries.

---

## Epilogue: You’ve Come a Long Way

You didn’t just learn about SQLite and PostgreSQL. You experienced them. You saw their limits, their strengths, and the kind of problems they’re each built to solve.

You’re now equipped to *choose* the right tool—not because someone told you, but because you’ve seen it in action.

Next up: DuckDB. Bigger data, no server, blazing speed.

Let’s see what happens when your data grows even more—and your questions grow with it.

---

