
---

# Making Data Work Faster and Smarter with ClickHouse Compression

*How ClickHouse saves memory—and makes you look like a performance wizard!*

Let’s have a real talk: when you’re working with data, speed matters. But so does **memory**. And guess what? The two are **closely connected**.

More memory usage usually means slower performance, higher cloud costs, and heavier processing. So the big question is:

**How do we make data processing fast *and* efficient?**

The answer lies in **compression**—and ClickHouse has some amazing tools up its sleeve to help you with that.

---

### Why Does Memory Matter?

Think of your computer’s memory like your study table. The less cluttered it is, the easier it is to work. Similarly, when your system handles compressed data, it:

* Reads data faster
* Uses less RAM
* Performs better during queries

So saving memory isn’t just a nice bonus—it’s **essential** to making your pipelines lightning fast.

---

### ClickHouse and Compression: A Smart Duo

ClickHouse uses **specialized codecs** (Thinking what codecs mean? Search it on google!) to compress your data while storing it. These aren’t general-purpose compression tools like ZIP files. These are **smart codecs** that know how to handle **patterns** in data.

Let’s explore them one by one—don’t worry, we’ll keep it super clear and practical!

---

### 🔹 Delta Codec

The `Delta` codec stores **differences between consecutive numbers**, instead of the full values.

#### Imagine this column of timestamps:

```
Original:   100, 102, 104, 106
Delta:      100, 2,   2,   2
```

That’s **much smaller** to store and faster to scan. This works great for:

* Auto-incrementing IDs
* Timestamps
* Any steadily increasing sequence

```sql
 id UInt64 CODEC(Delta, LZ4)
```


[Read More ](https://clickhouse.com/docs/sql-reference/statements/create/table#delta)
---

### 🔹 DoubleDelta Codec

This one takes it up a notch. It compresses the **change in the change**—yes, it sounds wild, but stay with me.

#### Example:

```
Original:      100, 103, 106, 109
Delta:         100, 3,   3,   3
Double Delta:  100, 3,   0,   0
```

Perfect for:

* Regular intervals (like sensor readings every 5 minutes)
* Sequential logs

```sql
temperature Int32 CODEC(DoubleDelta)
```

[Read More](https://clickhouse.com/docs/sql-reference/statements/create/table#doubledelta)
---

### 🔹 GCD Codec

GCD stands for **Greatest Common Divisor**. This one is super smart for values that share a mathematical pattern.

#### Example:

```
Original:   24, 28, 16, 24, 8
GCD = 4
Compressed: 6, 7, 4, 6, 2
```

Smaller numbers = less memory.

```sql
amount Int64 CODEC(GCD)
```

Great for:

* Financial data
* Quantities with common units

[Read More](https://clickhouse.com/docs/sql-reference/statements/create/table#gcd)
---

### 🔹 Gorilla Codec

This one is designed specifically for **time series data**, especially floating-point numbers like CPU usage or temperature.

It uses advanced tricks to store repeating values and tiny changes more efficiently.

Great for:

* Monitoring systems
* IoT sensor data
* Real-time analytics

```sql
cpu_load Float32 CODEC(Gorilla)
```

[Read More](https://clickhouse.com/docs/sql-reference/statements/create/table#gorilla)
---

### Real-World Analogy: Packing Your Bag Efficiently

Imagine you're packing a suitcase. Instead of throwing in your clothes randomly, you:

* Roll them tightly (like delta compression)
* Stack similar clothes together (like gorilla compression)
* Remove unnecessary duplicates

That’s what these codecs do to your data. They **pack it smartly**, so it fits better and moves faster.

---

### Hands-On Memory Comparison (Try This!)

Let’s say you have two tables:

#### 1. Without compression:

```sql
CREATE TABLE no_compression (
    id UInt64,
    created_at DateTime
) ENGINE = MergeTree
ORDER BY id;
```

#### 2. With compression:

```sql
CREATE TABLE with_compression (
    id UInt64 CODEC(Delta, LZ4),
    created_at DateTime CODEC(DoubleDelta, LZ4)
) ENGINE = MergeTree
ORDER BY id;
```

Now insert the same 1 million rows into both, with increasing IDs and timestamps.

```sql
INSERT INTO ... SELECT number, now() + number FROM numbers(1000000);
```
(Place both table name in the place "..." one by one)

Then check the size on disk:

```sql
SELECT
  table,
  formatReadableSize(sum(bytes_on_disk)) AS disk_usage
FROM system.parts
WHERE table IN ('no_compression', 'with_compression')
GROUP BY table;
```

**You’ll likely see 30–70% space savings!**
Less disk = faster reads = happier you.

---

### Try This Out!:

Let’s get hands-on and reinforce what you’ve learned.

---

#### 1. **Create Two Tables: With and Without Codecs**

Use the example above. Insert 1 million rows and compare their sizes using `system.parts`.

---

#### 2. **Guess the Best Codec**

Pick a column type (like timestamps or float values) and *guess* which codec would compress it best. Then test it by creating sample tables with that codec and checking `bytes_on_disk`.

---

#### 3. **Read More about Codecs**

This is a great official link to bookmark:

 [https://clickhouse.com/docs/sql-reference/statements/create/table#specialized-codecs](https://clickhouse.com/docs/en/sql-reference/statements/create/table/#codec)


---
