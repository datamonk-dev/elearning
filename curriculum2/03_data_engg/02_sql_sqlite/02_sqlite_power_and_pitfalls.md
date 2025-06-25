# The Case of the Slowdown: A SQLite Mystery

It started out as a simple job. A small file. A few rows. A clean table.

You—our data detective—were tasked with running some analysis on a dataset of people. A hundred rows? A thousand? Nothing serious. SQLite was perfect for the job.

But like all good mysteries, things were about to get interesting.

## Act 1: The Calm Before the Storm

**The Dataset:** A neat little CSV file—`people_small.csv`—containing around 1,000 rows. Basic info: name, age, country, gender, job title.

**The Task:** Just a few questions.

- How many people per country?
- What's the average age by gender?
- Who are the top 10 most common job titles?

In your notebook or terminal, you set things up:

```python
import sqlite3
import pandas as pd

df_small = pd.read_csv("people_small.csv")
conn = sqlite3.connect("people_case.db")
df_small.to_sql("people", conn, if_exists="replace", index=False)
conn.close()
```

In SQL:

```sql
SELECT country, COUNT(*) FROM people GROUP BY country;
SELECT gender, AVG(age) FROM people GROUP BY gender;
SELECT job_title, COUNT(*) FROM people GROUP BY job_title ORDER BY COUNT(*) DESC LIMIT 10;
```

Everything works. Fast. Smooth. Effortless. Case closed?

Not quite.

## Act 2: The Plot Thickens

A new dataset arrives. Same structure, but ten times larger. Then a hundred times.

**The File:** `people_large.csv` – 1,000,000 rows.

**The job?** Same queries. Just... more data.

You adjust your script:

```python
df_large = pd.read_csv("people_large.csv")
conn = sqlite3.connect("people_case.db")
df_large.to_sql("people", conn, if_exists="replace", index=False)
conn.close()
```

You rerun the queries.

At first—nothing unusual. But then:

- Longer wait times
- RAM usage spikes
- Occasional system lag
- Less feedback on what's happening under the hood

You try a slightly more complex query:

```sql
SELECT country, gender, AVG(age)
FROM people
GROUP BY country, gender
ORDER BY AVG(age) DESC;
```

It runs... eventually. But you feel it. SQLite is working hard.

You're not even doing anything fancy. No dashboards. No joins. Just counting and grouping.

## Act 3: The Unexpected Visitor

You add a second table. A CSV with salary data—`jobs_large.csv`.

```python
df_jobs = pd.read_csv("jobs_large.csv")
conn = sqlite3.connect("people_case.db")
df_jobs.to_sql("jobs", conn, if_exists="replace", index=False)
conn.close()
```

Then you try this:

```sql
SELECT p.name, j.salary
FROM people p
JOIN jobs j ON p.id = j.person_id
WHERE j.salary > 100000
ORDER BY j.salary DESC;
```

You wait. And wait. Your machine warms up. And you start asking:

- Why is this slow?
- Where's the execution plan?
- Should I add indexes? How?
- Can SQLite even handle this scale?

SQLite hasn't failed you—it's just showing you where the boundaries are. It's not broken. It's just... out of its depth.

## Act 4: Debrief

You've uncovered something important:

- SQLite is fast and lightweight—but not built for big analytical workloads
- Performance drops as data size grows
- There's no built-in indexing strategy unless you configure it manually
- No multi-user handling, no advanced query optimization, no visibility into the "why" when things slow down

What started as a quick job just became a signal.

Something stronger is needed. Something built for data at scale.

And just like in every good mystery... a new character is about to arrive.

## Your Assignment

Try it all yourself.

1. Run the same queries on `people_small.csv` and `people_large.csv`
2. Observe the import time and query speed
3. Try running multiple queries or joining two large tables
4. Write down when the performance becomes a bottleneck
5. Ask yourself: what could improve this?

This is where many data professionals find themselves—facing questions SQLite wasn't meant to answer alone.

In the next chapter, we meet a tool designed for this scale.

---

**Ready to see how PostgreSQL steps in?**

*Let me know when you'd like to move into PostgreSQL: Scaling the Investigation—where we'll rerun the exact same tasks and compare how things change.*