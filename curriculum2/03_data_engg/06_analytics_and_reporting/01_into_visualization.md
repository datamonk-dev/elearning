
---

###  Tools & Solutions for Data Visualization

Now that you know *why* visualization matters for a data engineer, let’s get to the **“how.”**

You’re sitting on cleaned, transformed data. Now what?

Time to bring that data to life—with **charts**, **dashboards**, and **interactive stories**. But first…

---

###  Let’s Talk About Graphs (But Keep It Chill)

There are dozens of chart types—but you don’t need to memorize them all.

Here’s a quick peek at the classics:

| Type           | Use Case                                    |
| -------------- | ------------------------------------------- |
| **Line Chart** | Trends over time (sales, users, etc.)       |
| **Bar Chart**  | Compare categories (top customers, cities)  |
| **Pie Chart**  | Percent breakdowns (meh, not always useful) |
| **Histogram**  | Distributions (rental time of day)          |
| **Heatmap**    | Geographical or density-based patterns      |

Want to explore more?
Check this out:  [From Data to Viz](https://www.data-to-viz.com/)

---

###  SQL Is Your Visualization Superpower

Even when you’re using tools with fancy drag-and-drop UIs, **it’s still SQL** doing the heavy lifting underneath.

If you understand SQL well, you’re already halfway to building powerful dashboards.

Let’s see how it actually works behind the scenes…

---

####  Imagine You Want This Chart:

> **“Top 5 Customers by Rental Spend”**
> A bar chart showing names on the X-axis, and total spending on the Y-axis.

Here’s how you'd build it using plain SQL (on the Sakila DB):

```sql
SELECT
  c.first_name || ' ' || c.last_name AS customer_name,
  SUM(p.amount) AS total_spent
FROM
  customer c
JOIN
  payment p ON c.customer_id = p.customer_id
GROUP BY
  customer_name
ORDER BY
  total_spent DESC
LIMIT 5;
```

####  What Just Happened?

* `customer_name` → **X-axis** (Dimension)
* `total_spent` → **Y-axis** (Metric)
* `GROUP BY` → Aggregates per customer
* `ORDER BY` → Sort for ranking
* `LIMIT 5` → Show only the top 5

Boom—this is the logic behind that chart you’ll drag into a dashboard!

---

###  Dimensions vs Metrics: Know the Difference

> A concept that trips people up—but it’s actually simple once you see it.

| **Term**  | **What It Means**                  | **Example**               |
| --------- | ---------------------------------- | ------------------------- |
| Dimension | What you’re grouping or slicing by | Customer, Genre, Date     |
| Metric    | What you’re measuring or counting  | Total Spend, Rental Count |

In SQL:

* Dimensions = fields in `GROUP BY`
* Metrics = fields in `SUM()`, `COUNT()`, `AVG()`, etc.

---

### Try This – The Stakeholder Has a Question...

> You’re working as a junior data engineer at a movie rental company (using Sakila dataset again!!).
>
> Your product manager drops this in your inbox:

> *“Hey! I want to understand what days of the week are the busiest for rentals. I want to see it quickly on a chart. Can you whip something up?”*

Now pause. Ask yourself:

---

###  How Do You Break This Down?

**1. What’s the *dimension* here?**
→ What are we grouping the data by?

**2. What’s the *metric* we’re measuring?**
→ What are we counting or summing?

**3. What would make the best chart to show this?**
→ Do we want to show comparisons, trends, parts of a whole?

---

### How Would You Do It in SQL?

> (You don’t have to query it out now, just think about which table, which fields, and what you’d `GROUP BY`.)

---
