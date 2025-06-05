## Why tabular data?

Many kind of important data is stored in spreadsheets
- Balance sheet: debit and credit
- Financial data
- transactions
- employee list
- student list


## Why relational ??
For example, a bank stores customer's static data in a table and transactions data in another table. These tables are related through `customer_id` column present in both the tables.

## Different RDMS systems

Sqlite: <1MB. started in 2001. Written by Dr. Richard hipp. In-process embeddable database. Good first database.
mysql: popular, client server database. open-source. owned by Oracle.
postgresql: most advanced open-source database. written in C. oldest open-source database. Initial release in 1996

---

## **Course Module: Introduction to Relational Databases with SQLite**

---

### **Lesson 1: Why Tabular Data Matters (and You Already Use It!)**

#### Concepts:

* Understanding structured data
* Familiarity with rows, columns, and tables
* Real-world examples: spreadsheets, CSVs, and online forms

#### Friendly Narrative:

"Ever used Microsoft Excel or Google Sheets? Then congrats—you’ve already worked with tabular data! From your college attendance sheet to a Netflix watchlist, tables are everywhere. But while spreadsheets are awesome for small tasks, what happens when your data grows… a lot?"

### **Lesson 2: Why We Need Relational Databases**

#### Concepts:

* Introduction to data relationships
* The problem of redundancy and data inconsistency
* Relational thinking: customers, orders, products

#### Real-Life Story:

"Imagine you work at a bank. You have customers, each with multiple accounts and thousands of transactions. Storing all of this in one giant spreadsheet? Yikes! What if a customer changes their name—you’d need to update it in hundreds of rows!"

#### Practical Examples:

* Banks: Customers ↔ Accounts ↔ Transactions
* E-commerce: Users ↔ Orders ↔ Products
* Universities: Students ↔ Courses ↔ Grades

#### Takeaway:

Relational databases *link* your data in logical ways—saving space, reducing errors, and making your applications much smarter.

---

### **Lesson 3: Comparing Relational Database Systems (RDBMS)**

#### Key Concepts:

* Overview of popular RDBMS: MySQL, PostgreSQL, SQL Server, SQLite
* When and why to use each
* Emphasis on trade-offs, performance, and ease of setup

#### Comparison Table:

| Feature             | MySQL    | PostgreSQL     | SQL Server | **SQLite**                            |
| ------------------- | -------- | -------------- | ---------- | ------------------------------------- |
| Open Source         | ✅        | ✅              | ❌          | ✅                                     |
| Server Setup Needed | ✅        | ✅              | ✅          | ❌ (Zero-config)                       |
| Beginner Friendly   | 🤷‍♂️    | 🤷‍♀️          | ❌          | ✅                                     |
| File-based Storage  | ❌        | ❌              | ❌          | ✅                                     |
| Ideal Use Case      | Web apps | Data analytics | Enterprise | **Learning, small apps, prototyping** |

#### Special Focus: **Why SQLite is a Great Starting Point**

> “SQLite is like the bicycle of databases—simple, lightweight, and perfect for learning how to ride before jumping into a car.”

* No installation hassles—just one file and you’re up and running!
* Used in mobile apps (yes, even your iPhone and Android apps!)
* Great for building projects and learning SQL without needing a server
* Perfect stepping stone before you graduate to MySQL or PostgreSQL

#### Why You'll Love It:

* You don’t need to be a DevOps guru to use it
* You’ll see results instantly—write queries, get answers!
* It's beginner-friendly *without* dumbing things down

