# The Case of the Slowdown: A SQLite Mystery

It started out as a simple job. A small file. A few rows. A clean table.

You—our data detective—were tasked with running some analysis on a dataset of people. A hundred rows? A thousand? Nothing serious. SQLite was perfect for the job.

But like all good mysteries, things were about to get interesting.

### Act 1: The Calm Before the Storm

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

### Act 2: The Plot Thickens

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

### Act 3: The Unexpected Visitor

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

### Act 4: Debrief

You've uncovered something important:

- SQLite is fast and lightweight—but not built for big analytical workloads
- Performance drops as data size grows
- There's no built-in indexing strategy unless you configure it manually
- No multi-user handling, no advanced query optimization, no visibility into the "why" when things slow down

What started as a quick job just became a signal.

Something stronger is needed. Something built for data at scale.

And just like in every good mystery... a new character is about to arrive.


### Assignment: Exploring Performance with SQLite
Let’s put your learning into action by trying things out for yourself. This small experiment will help you understand where SQLite shines and where it starts to struggle.

Follow the steps below like a mini project:

#### Step-by-Step Instructions
1. **Load the Data**

    - Use the same queries you learned earlier on two different files:
        - [people_small.csv](https://share.google/GChbpfeoMuDm0Hh7L)
        - [people_large.csv](https://share.google/GChbpfeoMuDm0Hh7L)
    - Import them into SQLite and check how long it takes.
2. **Try These Queries**<br>
    Run the following SQL queries on both datasets (people_small and people_large):

    - Query 1: Count how many people are in the dataset.
    - Query 2: Find all people older than 50.
    - Query 3: Get the average salary by job title.
    - Query 4: Find the top 5 highest-paid people.
    - Query 5 (Optional Advanced): Find how many people work in each city.

3. **Measure Query Performance**
    - Time how long each query takes on both datasets.
    - You can use a timer or your code tool's execution time log.
4. **Push It Further**

    - Try running multiple queries back-to-back.
    - Or create a second large table and try a `JOIN` query across them.
5. **Record What You Observe**

    - When does it start slowing down?
    - Do some queries take longer than others?
---
This kind of slowdown is a common point for many real-world data engineers. SQLite is lightweight and great for small-scale work—but it has limits.

### Submission guidelines

1. **GitHub Submission:**
- Create a subdirectory under the `datamonk-internship_projects` repository named `data_eng` on your GitHub account.
- **Your Task:** <br>Perform all five steps above using both people_small.csv and people_large.csv.
Your code should include:

    - Data import steps
    - At least three SQL queries (with timing)
    - A join between two large tables
    - Comments or print statements showing observations

- **What to Submit:**<br>
    - Push the full project folder to GitHub. This should include:
    - A screenshot of terminal logs showing successful query timings or joins

2. **Screenshot Submission:**
    - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.
