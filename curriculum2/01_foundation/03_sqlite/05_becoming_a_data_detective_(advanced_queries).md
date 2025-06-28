The database is built, it's populated, and you've proven you can get data in and out. But the real power of a database isn't in storing data, it's in asking it questions.

This is the final and most important module. We're going to turn our simple bug tracker into a powerful reporting tool. This is the "boss level." Let's begin.
* * *

### **Becoming a Data Detective (Advanced Queries)**

Your `bug_tracker.db` file is no longer just a container; it's a source of truth. But that truth is only useful if you can extract it. A project manager doesn't want a raw dump of tables; they want answers: "Who is overloaded? What are our highest priority open bugs? Are we fixing things faster than they're being reported?"

This module is about learning to ask those questions with SQL.
* * *

#### **Filtering and Sorting - Finding the Needle**

So far, you've used `SELECT *`, which is the equivalent of dumping the entire filing cabinet onto the floor. To be a detective, you need precision tools: `WHERE` and `ORDER BY`.
* `WHERE` lets you filter rows based on a condition.
  
* `ORDER BY` lets you sort the results.
  
**Challenge 1:** Write a query to find all bugs with a 'High' priority. Then, write a *separate* query to find all bugs that are still 'Open', and sort them by the date they were reported, starting with the oldest.
* **Resource:** [SQL WHERE and ORDER BY Clauses Tutorial](https://www.w3schools.com/sql/sql_where.asp)
  
* * *

#### **Aggregates and Grouping - Seeing the Big Picture**

Individual bug reports are useful, but managers want summaries. This is where aggregate functions (`COUNT`, `AVG`, `SUM`, etc.) combined with the `GROUP BY` clause become your superpower. `GROUP BY` bundles rows together so you can run calculations on each group.
**Challenge 2:** First, find the total number of bugs in your system. That's a simple `COUNT`. Now for the real question: How many bugs is each programmer assigned? You'll need to group your results by the programmer's ID.
* **Resource:** [SQL GROUP BY and COUNT Explained](https://www.w3schools.com/sql/sql_count_avg_sum.asp)
  
* * *

#### **JOINs - Connecting the Dots**

Your last query gave you a count of bugs per `programmer_id`. That's not very user-friendly. Who is programmer `1`?

This is the moment our relational design pays off. The `JOIN` clause lets you temporarily stitch tables together based on their relationship. You can combine the `Bugs` table and the `Programmers` table in a single query to get a meaningful report.

**Challenge 3:** Write a single query that creates a report showing the bug `description`, its `status`, and the programmer's `name`. This requires "joining" the two tables on the `programmer_id`.
* **Resource:** This is a critical concept. Watch this short, clear video explanation of `INNER JOIN`.
  
* **Video:** [A Visual Explanation of SQL Joins](https://blog.codinghorror.com/a-visual-explanation-of-sql-joins/)
  
* * *

### **Your Final Mission: The Project Manager's Dashboard**

You're no longer a trainee; you are the database expert for this project. The project manager has come to you with a list of urgent questions. Your final mission is to write the single SQL query that answers each one.
**Write the SQL query for each of the following requests:**

1. How many programmers do we have on the team?
  
2. What are the different priority levels we are using for our bugs? (The answer should not have duplicates).
  
3. Which programmer is assigned the bug with the description "Crashes on startup"?
  
4. How many bugs are currently 'Open'?
  
5. What is the name of the programmer who has the most bugs assigned to them? (This is tough. It will require `GROUP BY`, `ORDER BY`, and `LIMIT`).
  
6. **The Boss Challenge:** List the names of all programmers who are assigned to more than one bug. (This will require everything you've learned: `JOIN`, `GROUP BY`, and a new clause, `HAVING`, which is like `WHERE` but for groups).
  
* **Hint for #6:** You'll need to research the `HAVING` clause. It filters the results *after* they have been grouped by `GROUP BY`.
  
* * *

These are the fundamental skills of a data-conscious engineer. You didn't just learn about SQLite; you learned how to think structurally about data, a skill that will serve you in any project, with any language, for the rest of your career.

Your `bug_tracker.db` is now your personal sandbox. Keep adding features. Think about what else you could track. A `comments` table? A table for `projects`? The power is now in your hands. Well done.