# Chapter 2: Scaling the Investigation – Enter PostgreSQL

The SQLite case gave you clues: growing data, slowing performance, and more questions than answers. It wasn't failure—it was friction. Now, it's time to bring in a more capable investigator.

PostgreSQL doesn't just handle data—it understands it. It's built for complex queries, large datasets, parallel execution, and fine-grained control.

Let's reopen the same case files—but this time, with more firepower.

## Scene 1: Replaying the Same Case – But with PostgreSQL

You'll use the exact same dataset (`people_large.csv`) and repeat the same tasks. But you're no longer guessing what's going on behind the scenes. PostgreSQL gives you tools to see, optimize, and scale.

We won't cover how to install PostgreSQL or how to connect to it—you've already done that. Let's dive straight into the experience.

### Step 1: Load the Large Dataset into PostgreSQL

Using Python with sqlalchemy:

```python
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://username:password@localhost:5432/databasename")

df = pd.read_csv("people_large.csv")
df.to_sql("people", engine, if_exists="replace", index=False)
```

You'll notice the import might still take time—it's a large file. But PostgreSQL doesn't struggle. It digests.

### Step 2: Run the Same Queries – Observe the Difference

```sql
SELECT country, COUNT(*) 
FROM people 
GROUP BY country 
ORDER BY COUNT(*) DESC;
```

```sql
SELECT gender, AVG(age) 
FROM people 
GROUP BY gender;
```

```sql
SELECT job_title, COUNT(*) 
FROM people 
GROUP BY job_title 
ORDER BY COUNT(*) DESC 
LIMIT 10;
```

The response?

**Faster. Smoother.** PostgreSQL uses multiple CPU cores, efficient memory usage, and built-in caching. Queries that felt sluggish in SQLite are crisp here—even without indexing.

### Step 3: Introduce Indexes – And Feel the Boost

Let's say you'll be filtering a lot on job title and country. Try this:

```sql
CREATE INDEX idx_country ON people(country);
CREATE INDEX idx_job_title ON people(job_title);
```

Now re-run this:

```sql
SELECT country, COUNT(*) 
FROM people 
WHERE country = 'United States'
GROUP BY country;
```

Or:

```sql
SELECT job_title, COUNT(*) 
FROM people 
WHERE job_title = 'Software Engineer'
GROUP BY job_title;
```

You'll likely feel the speedup.

PostgreSQL isn't just doing the query—it's planning it. You can even peek behind the curtain:

```sql
EXPLAIN ANALYZE SELECT country, COUNT(*) FROM people GROUP BY country;
```

This tells you exactly what PostgreSQL did: whether it scanned sequentially, used indexes, or parallelized operations.

### Step 4: Let's Do Joins Again

Remember the join that strained SQLite?

Now try this in PostgreSQL:

```python
df_jobs = pd.read_csv("jobs_large.csv")
df_jobs.to_sql("jobs", engine, if_exists="replace", index=False)
```

Then:

```sql
SELECT p.name, j.salary
FROM people p
JOIN jobs j ON p.id = j.person_id
WHERE j.salary > 100000
ORDER BY j.salary DESC;
```

PostgreSQL handles it with confidence. Joins, filters, sorts—it thrives under that load. If you're running this on a modern machine, you might see it using all available resources to optimize your query in real time.

### Step 5: Zooming Out – What Just Happened?

In SQLite, you felt like a passenger. In PostgreSQL, you're the driver.

Here's what made the difference:

| Capability | SQLite | PostgreSQL |
|------------|--------|------------|
| Query planning | None | Yes (EXPLAIN, cost-based planner) |
| Parallel execution | Limited | Yes |
| Indexing | Manual, less effective | Highly effective, varied options |
| Concurrency | Single user | Multi-user, multi-process |
| Optimizations | Minimal | Extensive |

## Try This

1. Import the same `people_large.csv` file into PostgreSQL.
2. Run group-by queries and measure performance.
3. Add indexes and rerun the same queries—what changes?
4. Perform a join with a second table like `jobs_large.csv`.
5. Use `EXPLAIN ANALYZE` to understand how PostgreSQL executes your queries.

## What to Notice

- PostgreSQL scales naturally with size and complexity.
- You get visibility into performance, not just results.
- You have options—indexing, tuning, parallelism.

And yet... even PostgreSQL has its limits.

What if you didn't want to manage infrastructure? What if you had billions of rows? What if your workload was more analytics than transactional?

That's where our next stop begins.

---

*Let me know when you're ready for **Chapter 3: Enter DuckDB – The Lightning-Fast Analyst***