### Data Visualization for Analytics & Reporting
Continue building your expertise in data visualization with this hands-on project focused on analytics and reporting.

### Part 1: Getting Started with Matplotlib & Seaborn

Let's warm up by practicing with some classic built-in datasets like `tips`.  
These exercises will help you get familiar with basic visualizations.

#### Try This Out!

#### 1. Plot a Histogram of Tip Amounts  
Use the `tips` dataset and visualize how tip values are distributed.

> Hint: Use `plt.hist()` or Seaborn's `sns.histplot()`.

---

#### 2. Compare Total Bills by Time of Day  
Use a bar chart to compare lunch vs. dinner bills.  
Check the `time` column in the `tips` dataset.

> Pro Tip: Use `groupby()` with `barplot()`.

---

#### 3. Draw a Box Plot of Total Bill by Day  
Box plots help spot outliers and show value spread.  
Plot `total_bill` grouped by `day`.

> Try Seaborn's `sns.boxplot()`.

---

#### 4. Customize a Heatmap  
Choose any numeric dataset (like `flights` or `iris`) and create a heatmap.  
Change the color palette using `cmap` (e.g., `'YlGnBu'`).

> Explore other palettes like `'coolwarm'`, `'magma'`, or `'viridis'`.

---

Once done, push your work to GitHub and write a small README explaining what each chart tells you.

---

### Part 2: Dashboarding with Apache Superset & Sakila Dataset

Let's level up!  
You'll now work with the **Sakila** movie rental dataset and visualize real business insights using **Apache Superset**.

#### Try This Out!

#### 1. Top 5 Rented Genres  
Write a SQL query to find the top 5 rented genres.  
Visualize the results with a bar chart.

> Bonus: Add a filter for the most recent quarter.

---

#### 2. Avg Rental Duration by Genre  
Calculate rental duration using `(return_date - rental_date)` and average it by genre.  
Display it using a **horizontal bar chart**.

---

#### 3. Most Active Customer  
Find the top 10 customers by total rentals.  
Visualize with a pie or bar chart.

> Tip: Try grouping by `customer_id` or `name`.

---

#### 4. Rentals Over Time  
Create a line chart showing the number of rentals over time.  
Apply a **rolling average filter** to smooth the curve.

> Look up "rolling average" in Superset's time-series options.

---

#### 5. Add an Interactive Filter (Advanced)  
Explore Jinja templating to make your dashboard more dynamic.  
Helpful links:  
- [Jinja + Superset YouTube Tutorial](https://youtube.com)  
- [Medium Guide to Jinja Templates](https://medium.com)

---

### Submission guidelines
1. **GitHub Submission:**
   1. Create a GitHub repo named `data-visualization-project`.
   2. Add two folders:
      - `part-1-matplotlib`
      - `part-2-superset`
      -  Include a screenshot of each chart.

2. **Screenshot Submission:**
   - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.