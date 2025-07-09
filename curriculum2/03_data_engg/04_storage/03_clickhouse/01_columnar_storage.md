
---

### Why Columnar Storage Matters in Data Engineering

*Making data queries lightning fast (and making your life easier!)*

You’re about to step into a world where you'll work with *a lot* of data. And often, you’ll find yourself doing things like:

* Counting how many rows match a condition
* Finding the **average** age, income, or rating
* Calculating **totals**, **maximums**, or **percentages**

These are all tasks where you *don’t* need every piece of data—just certain columns.

So here's the big question:
**Why should your database bother scanning data you don’t even need?**

That’s exactly what **columnar storage** is designed to solve.

Let’s break it down.

---

### The Problem with Row-Based Storage

Traditional databases (like MySQL or PostgreSQL) store data **row by row**. That means all the columns of a row are stored together.

Imagine a student record:

| Name  | Age | Mobile Number | GPA |
| ----- | --- | ------------- | --- |
| Aisha | 20  | 9999999999    | 3.8 |
| Ravi  | 21  | 8888888888    | 3.5 |
| Meena | 22  | 7777777777    | 3.9 |

In a row-based database, these are stored like:

```
Row 1 → Name, Age, Mobile, GPA
Row 2 → Name, Age, Mobile, GPA
Row 3 → Name, Age, Mobile, GPA
```

Now let’s say you want to know: **What’s the average age of all students?**

In a row-based system, the database still reads **every column in every row**—even the mobile numbers and names you don’t care about.

Not very efficient, right?

---

### How Columnar Storage Fixes This

In columnar storage, data is stored **column by column**, like this:

```
Column: Name  → Aisha, Ravi, Meena
Column: Age   → 20, 21, 22
Column: Mobile → 9999999999, 8888888888, 7777777777
Column: GPA   → 3.8, 3.5, 3.9
```

So if you only want to calculate the average age, the system **just reads the "Age" column**—ignoring everything else. That makes the query **blazingly fast**.

---

### Real-World Analogy: Focus Only on What You Need

Let’s say you’re grading papers in a classroom. You only need to check the **math scores** of 100 students. But someone hands you their entire school file: attendance, address, blood group, hobbies...

Wouldn’t it be better if you just had a single sheet with **only math scores**?
That’s what columnar storage gives you.

No clutter. No delay. Just the data you care about.

---

### Real-Time Speed Comparison

Let’s make this practical.

#### Test 1: Row-based Storage (Traditional DB)

```sql
SELECT AVG(age) FROM students;
```

Time taken: \~1.5 seconds
(Reads entire rows, including mobile numbers and names)

#### Test 2: Columnar Storage (ClickHouse)

```sql
SELECT AVG(age) FROM students;
```

Time taken: \~0.1 seconds
(Reads *only* the "age" column)

Multiply that speed gain across **millions** or **billions** of rows—and you’ll see why columnar storage is a game-changer in data engineering.

---

### Where You'll Use Columnar Storage

You’ll encounter columnar databases in:

* **Analytics dashboards** (e.g. marketing KPIs)
* **Monitoring systems** (e.g. server metrics)
* **Big data platforms** (e.g. OLAP workloads)
* **Real-time reporting** tools

Popular tools that use columnar storage:

* **ClickHouse** (our star today)
* **Apache Parquet** (a file format)
* **Amazon Redshift**
* **Google BigQuery**

---

### You’ve Got This!

Columnar storage isn’t just a cool feature—it’s a **superpower** for any data engineer working with analytical workloads.

By focusing only on the columns you need, you save **time**, **money**, and **computing power**.

And remember—don’t stress if this felt a little abstract at first. Like most tech, it clicks best when you *use* it. You're doing great by learning step by step!

---

###  Try This Out!:

Time to put your learning into practice!

---

#### 1. **Watch a Row vs. Column Storage Demo**

This 3-minute video shows how columnar databases outperform row-based ones:
👉 [Row vs Column Stores Explained](https://youtu.be/1MnvuNg33pA?si=OXs4Krm5M8G0NSry)

---

#### 2. **Compare a Row vs Column Query**

First you need a dataset! Search one and load that dataset in both (postgres and clickhouse) of the database.

Then compare them by running the same query.

What’s the time difference? Record your findings!

---

#### 4. **Draw It Out!**

On paper, draw a mini-table with 5 students and 4 columns (name, age, mobile, GPA).
Then re-draw it in a columnar format.
Label what gets read in a query like: “Get average GPA”.

---

#### 5. **Explain to a Friend**

Teaching is the best way to learn!
Try explaining to a friend or classmate:
“What is columnar storage and why does it make queries faster?”

Bonus: If they say “wow”—you’re officially a data engineer in training.

---

