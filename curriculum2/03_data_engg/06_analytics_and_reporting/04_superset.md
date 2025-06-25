
---

#  Getting Started with Apache Superset (With Sakila Examples)


Superset helps you build **no-code dashboards** and **SQL-based charts** with ease.

Let’s walk through how to:

1.  Set up Superset
2.  Load the **Sakila** dataset
3.  Create insightful charts
4.  Connect to great tutorials for next steps

---

##  1. Quick Setup (Local – Docker Recommended)

A super easy way to get started:

```bash
git clone https://github.com/apache/superset.git
cd superset
docker-compose -f docker-compose-non-dev.yml up
```

Once it’s running:

* Open your browser to `http://localhost:8088`
* Login with: **admin/admin**
  ([superset.apache.org][1], [dataengineeracademy.com][2], [youtube.com][3])

Need more detailed installation instructions?
Check out the **Data Engineer Academy** walkthrough — it covers Docker, pip install, SQL Lab, and dashboards step by step ([dataengineeracademy.com][2]).

---

##  2. Load the Sakila Dataset

To add Sakila (or similar real-world data):

1. Load it into **MySQL** or **PostgreSQL**: You can use standard SQL loaders or MySQL Workbench.
2. In Superset, navigate to **Data → Databases → + Database**, and connect using a SQLAlchemy URI (e.g., `mysql://user:pass@host/sakila`). ([dagster.io][4], [superset.apache.org][1])
3. Then go to **Data → Datasets** and add your Sakila tables (like `rental`, `film`, `category`).

Bonus: YouTube has a clear video showing how to load Sakila from MySQL into Superset ([youtube.com][3]).

---

##  3. Create Charts with Sakila: Real-World Examples

### Example A: Popular Movie Genres

**SQL Lab → Explore** with this query:

```sql
SELECT c.name AS category, COUNT(*) AS rentals
FROM rental r
JOIN inventory i ON r.inventory_id = i.inventory_id
JOIN film f ON i.film_id = f.film_id
JOIN film_category fc ON f.film_id = fc.film_id
JOIN category c ON fc.category_id = c.category_id
GROUP BY c.name
ORDER BY rentals DESC;
```

→ Choose a **Bar Chart**, setting:

* X = `category`
* Y = `rentals`

### Example B: Rentals Over Time

```sql
SELECT DATE(rental_date) AS day, COUNT(*) AS rentals
FROM rental
GROUP BY day
ORDER BY day;
```

→ Visualize as a **Time-series Line Chart** and see trends emerge.

Want to go further? The official Superset docs show full dashboard creation and interactive filtering ([dataengineeracademy.com][2], [superset.apache.org][1]).

---

##  Want Visual Walkthroughs?

Here are two helpful YouTube guides with interactive demos:

[Apache Superset Introduction & Demo](https://www.youtube.com/watch?v=_1_rg5gAAjE&utm_source=chatgpt.com)

[Creating Filters in Superset Dashboards](https://www.youtube.com/watch?v=cafjAk7t5MM&utm_source=chatgpt.com)

---

## Try This Out! \:test\_tube:

Ready to get hands-on with Sakila in Superset? Try these beginner-friendly tasks:

### 1.  Top 5 Rented Genres

Write a SQL query, then visualize with a bar chart. Bonus: filter by most recent quarter.

### 2.  Avg Rental Duration by Genre

Calculate `(return_date – rental_date)` and graph it as a horizontal bar chart.

### 3.  Most Active Customer

Find top 10 customers by rental count and use a pie or bar chart.

### 4.  Rentals Over Time

Use a line chart with a rolling average filter (example in tutorials).

### 5.  Add an Interactive Filter (via Jinja)

Explore the Jinja templates guide on Medium to make dynamic, interactive dashboards ([youtube.com][3], [medium.com][6]).

---

