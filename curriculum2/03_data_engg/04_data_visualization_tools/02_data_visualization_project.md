### Visualizing the Sakila DVD Rental Data with Matplotlib

You’ve already learned the basics of SQL and how to explore a database.
Now, let’s bring the **Sakila DVD Rental** database (which you already know from foundational sqlite module!!) to life with some **visual storytelling** using **Matplotlib**.

The goal here is simple:
* Write SQL queries to get the data you need
* Plot it in a way that’s **clear and insightful**
* Tell a story about the DVD rental business

You will create **6–8 charts**, covering different basic types:
* Bar charts
* Pie charts
* Line charts
* Scatter plots (optional)
---

### Setup and Imports

```python
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to your Sakila database
conn = sqlite3.connect("sakila.db")
```
---

#### Example Chart — Monthly Rentals Over Time (Line Chart)

Here’s one example for you. The rest will be your challenge.

```python
# Query: Number of rentals per month
query = """
SELECT strftime('%Y-%m', rental_date) AS month, COUNT(*) AS rentals
FROM rental
GROUP BY month
ORDER BY month;
"""
df = pd.read_sql_query(query, conn)

# Plot
plt.figure(figsize=(10,5))
plt.plot(df['month'], df['rentals'], marker='o', color='skyblue')
plt.title('Monthly Rentals Over Time')
plt.xlabel('Month')
plt.ylabel('Number of Rentals')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()
```
---

### More Charts to Create

You now need to create **6–7 more charts**.
Here are ideas — **write the SQL yourself and plot**:

1. **Top 10 Most Popular Films** (Bar chart)

   * Find the films with the most rentals.

2. **Category Distribution** (Pie chart)

   * Show percentage of rentals by category (Comedy, Action, etc.).

3. **Revenue by Store** (Bar chart)

   * Compare total revenue between Store 1 and Store 2.

4. **Rentals by Day of the Week** (Bar chart)

   * See which day gets the most rentals.

5. **Top 5 Customers by Rentals** (Bar chart)

   * Show which customers rent the most DVDs.

6. **Average Rental Duration by Category** (Bar chart)

   * See if some genres are rented for longer.

7. *(Optional)* **Film Length vs. Rental Count** (Scatter plot)

   * See if movie length impacts popularity.
---

 **Tip:**
* Use different chart colors for clarity
* Always label your axis
* Rotate x-axis labels if they overlap
* Keep chart titles short but descriptive
---

### Submission guidelines
1. **GitHub Submission:**
- Create a subdirectory under the `datamonk-internship_projects` repository named `data_eng` on your GitHub account.
   - **Your Task:** Build a simple data visualization project.
   - Push the entire project directory to GitHub.
   - Including the screenshot of each chart.

2. **Screenshot Submission:**
   - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.