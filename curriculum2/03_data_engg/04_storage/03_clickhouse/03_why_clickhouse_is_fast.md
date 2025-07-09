
---

# Why ClickHouse is So Fast

*The secret sauce behind blazing-fast analytics at scale*
📘 Learn more: [Why ClickHouse is So Fast (Official Docs)](https://clickhouse.com/docs/concepts/why-clickhouse-is-so-fast)

Ever wonder *how* ClickHouse manages to crunch billions of rows in milliseconds? It’s not magic—it’s brilliant engineering. ClickHouse was built from the ground up to be fast, efficient, and scalable for analytical workloads.


---

### 1. Concurrent Inserts Are Isolated from Each Other

**Each insert writes to its own "data part"—no conflicts, no waiting.**

In ClickHouse, every insert operation creates a new file-like structure called a **data part**. These parts get merged in the background, independently of each other. Means that when you insert something in the table it is not directly merged, it first gets inserted then the data part files are made and then the **merge process** adds your entry in the table and deletes that data part file afterwords.

So multiple inserts can happen *at the same time*—without locking or slowing down the system.

Think of it like students dropping their assignments in separate inbox trays. No one has to stand in line.

📘 Learn more: [Concurrent Inserts Are Isolated](https://clickhouse.com/docs/concepts/why-clickhouse-is-so-fast#storage-layer-concurrent-inserts-are-isolated-from-each-other)

---

### 2. Inserts and SELECTs Don’t Block Each Other

**Writing and reading can happen at the same time—smoothly.**

When you're querying data in ClickHouse, it doesn’t get in the way of new inserts. That’s because ClickHouse uses separate **thread pools** for each task:

* Inserts
* Merges
* SELECT queries

Thread pools act like managers for different operations and operate independently from everything else.
They work in parallel, like different lanes on a highway. This isolation ensures blazing fast reads, even when data is streaming in live.

📘 Learn more: [Concurrent Inserts and SELECTs Are Isolated](https://clickhouse.com/docs/concepts/why-clickhouse-is-so-fast#storage-layer-concurrent-inserts-and-selects-are-isolated)

---

### 3. Merge-Time Computation (Not Insert-Time)

**ClickHouse defers heavy lifting to the merge phase.**

Other databases often do deduplication or aggregation when you insert that slowing things down.

ClickHouse takes a smarter approach:

* It inserts data quickly. (Also accepts the duplicate values at the insert time and then removing the old one at the merge time.)
* Then, during the **merge phase**, it does:

  * **Replacing merges**: keep only the latest version of a row
  * **Aggregating merges**: combine pre-aggregated values
  * **TTL merges**: delete or compress old data

This makes inserts light and fast while letting ClickHouse optimize everything later.

📘 Learn more: [Merge-Time Computation](https://clickhouse.com/docs/concepts/why-clickhouse-is-so-fast#storage-layer-merge-time-computation)

---

### 4. Data Compression Saves Space and Boosts Speed

**Codecs like Delta, GCD, and Gorilla reduce memory usage.**

**Refer 02_data_compression.md**

ClickHouse uses **smart codecs** to compress data efficiently:

* `Delta`, `DoubleDelta` for number sequences
* `GCD` for values with a common divisor
* `Gorilla` for time-series data

Compressed data = less to read = faster queries.

📘 Learn more: [Data Compression](https://clickhouse.com/docs/concepts/why-clickhouse-is-so-fast#storage-layer-data-compression)
(Also see your detailed guide on codecs!)

---

### 5. Vectorized Query Processing = All Cores, All In

**ClickHouse uses the full power of your CPU—every core, every instruction.**

Instead of processing one row at a time, ClickHouse processes batches of rows using SIMD (Single Instruction, Multiple Data).

Now think about this: check how many CPU cores your machine has. Imagine you have 1 million rows in a table. When you run a query, ClickHouse splits the data into chunks and distributes those chunks across all available CPU cores. Each core works on its portion in parallel, and then the results are combined.

And if your CPU cores are fully utilized and can't handle more load, no worries—you can scale out by starting additional ClickHouse servers on other machines. This way, your workload gets distributed across multiple systems, giving you even more computing power and resources.

This smart distribution is what makes ClickHouse incredibly fast—especially for large datasets.

That means:

* Faster CPU cache use
* Full CPU core parallelization
* Hardware-optimized instructions

ClickHouse scales **vertically** (across CPU cores) and **horizontally** (across nodes in a cluster). It adapts to your system like a performance ninja.

📘 Learn more: [Query Processing Layer](https://clickhouse.com/docs/concepts/why-clickhouse-is-so-fast#state-of-the-art-query-processing-layer)

---

### 6. Data Pruning: Skip the Irrelevant

**ClickHouse avoids reading data it doesn’t need.**

This is a beautiful feature.

#### Imagine This Like a Library:

Picture a giant library—that’s your database.

* Each **rack** in the library holds a **multiple subject**—Fiction, Science, History, etc. These racks represent the **columns** in columnar storage.
* Inside each rack, there are **sections** (called **granules** in ClickHouse) that hold groups of books like fiction, darma, mystery similarly    each granule holds about **8192 rows** of data in the database.
* Now here’s the clever part: **Each section has a label** on the outside telling you what kinds of books are inside—this is like the **metadata**.

### So What Happens When You Run a Query?

Let’s say you’re only interested in **Fiction** books.

You walk into the library and:

* **Ignore all sections of the racks that aren’t labeled “Fiction.”**

ClickHouse does the same thing.

When you run a query like:

```sql
SELECT * FROM books WHERE genre = 'Fantasy';
```

ClickHouse:
* **Look up the column file** (racks) from multiple column files.
* **Looks at the metadata** of each granule (section).
* **Skips any granule** where 'Fantasy' doesn’t even appear.
* That means it doesn’t have to read thousands of unnecessary rows.

### Why This Is So Powerful

Instead of checking every single row, ClickHouse checks **just the metadata** first. If the data isn’t relevant, it doesn’t even bother reading it.

And remember:

* **Granules** store 8192 rows each.
* So skipping even one granule = skipping **8192 rows** at once.
* Do this over millions of rows? That’s a **huge** speedup.

This technique is called **data pruning**, and it’s a big reason ClickHouse can answer your queries so fast.

📘 Learn more: [Data Pruning](https://clickhouse.com/docs/concepts/why-clickhouse-is-so-fast#storage-layer-data-pruning)

---

### Try This Out!:

Put your learning into action with these hands-on tasks!

---

#### 1. **Test Isolated Inserts and Queries**

In the ClickHouse Playground:

* Create a table
* Start inserting data in one tab continiously you will be need python script for that.
* Run SELECT queries in another tab (you can also make this run continue if you know **linux**)

Observe how fast everything stays—even while data is flowing in.

---

#### 2. **Experiment with ReplacingMergeTree**

Create a table with engine ReplacingMergeTree and insert duplicate rows.
See how ClickHouse only keeps the latest version after a while.

---

#### 3. **Write a Vectorized Query**

Try a big SUM or AVG query on a million rows.
ClickHouse will auto-vectorize it—but notice how fast it runs.

---
