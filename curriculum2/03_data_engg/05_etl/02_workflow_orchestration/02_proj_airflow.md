
---

### Rebuilding Our Weather ETL Project Using Apache Airflow

In our data engineering end to end project, we built a complete ETL pipeline in Python that did the following:

* Extracted hourly weather data for 500+ Indian cities using a public API.
* Transformed the data into daily and global weather summaries.
* Loaded and visualized the results using SQLite and Matplotlib.

Now, we’re going to level up by **automating the same workflow using Apache Airflow**. This will make our pipeline robust, scalable, and production-ready — all while keeping it modular and maintainable.

---

### Step 1: Install Apache Airflow

Before we start building, we need to set up Airflow in our local environment.

Follow the official Airflow installation guide here:
🔗 [Installing from PyPI – Apache Airflow Docs](https://airflow.apache.org/docs/apache-airflow/stable/installation/installing-from-pypi.html)

Make sure to:

* Use a virtual environment (`venv` or `conda`).
* Set up the Airflow home directory.
* Initialize the database with `airflow db init`.
* Start the web server and scheduler.

> Tip: Once installed, you can access the Airflow UI at `http://localhost:8080`

---

### Step 2: Understand Your Existing Python Workflow

Let’s quickly recall what we had in the Python version:

* **Extraction**: A script that used the WeatherAPI to fetch hourly data for a city and store it in a SQLite database.
* **Transformation**: Two steps — one that converted hourly data to daily averages, and another that summarized daily entries into global averages.
* **Loading**: We visualized the results using Matplotlib (optional in Airflow, but still possible with other tools that we will learn further in the content).

Now, with Airflow, we want to automate this exact logic.

---

### Step 3: Break Down the Workflow into Airflow Tasks

Airflow organizes workflows into **DAGs** (Directed Acyclic Graphs). Inside each DAG, we define **tasks**.

Your tasks will map directly to the Python functions you already wrote:

| Airflow Task          | Purpose                                         |
| --------------------- | ----------------------------------------------- |
| `create_tables`       | Create the necessary SQLite tables if not exist |
| `fetch_weather`       | Call the weather API and store hourly data      |
| `fetch_daily_weather` | Aggregate hourly data into daily summaries      |
| `global_average`      | Aggregate daily data into global summaries      |

Each of these tasks can be wrapped in Airflow's `@task` decorator and defined inside a single DAG.

---

### Step 4: Define Your DAG

> **IMPORTANT** Create a new Python file in your Airflow DAGs folder, which was created when you installed Airflow. If you don't see a dags folder inside the Airflow directory, don't worry — just create one. And the path would look like airflow/dags/dag_file.py. Then inside the dag file use the @dag decorator to define your DAG.

* Set it to run daily at midnight using cron syntax or anytime which you want and this here - (`"0 0 * * *"`) is the general way to set any job if you want to read more about this read from [here](https://uptimerobot.com/knowledge-hub/cron-monitoring/cron-expressions-complete-guide/?utm_source=chatgpt.com).
* Set `catchup=False` to avoid rerunning for past dates.
* Use Airflow’s built-in logging to track task progress it just makes your logs look understandable [know more](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/logging-tasks.html).
* Import your previously built functions (`fetch_and_store_weather`, `fetch_day_average`, etc.) and wrap them in Airflow @tasks every function is one task like how we did in the basic etl project [see the example](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html) .

Start by running it for a single city like `"Dispur"` and a specific date like `"2025-05-22"`. You can expand this later.

---

### Step 5: Use SQLite as Your Database (Optional but Easy)

Instead of switching to PostgreSQL or MySQL, you can stick with **SQLite** for now to keep things simple. This works perfectly for prototyping, and your existing schema (weather, daily\_weather, global\_weather) already fits well.

Make sure your table creation and data insertion logic is robust:

* Use `CREATE TABLE IF NOT EXISTS` to avoid errors.
* Use `INSERT OR IGNORE` or `ON CONFLICT DO UPDATE` to prevent duplicates.

You’ve already written clean and modular functions for this — now they just need to be called from Airflow tasks.

---

### Step 6: Connect the DAG Tasks

In Airflow, use the `>>` operator to define task dependencies:

```python
create_task >> fetch_weather_task >> fetch_daily_weather_task >> global_average_task
```

This ensures tasks run in the correct order:

1. Tables are created
2. Weather is fetched
3. Daily summary is generated
4. Global average is computed

Make sure all these task calls are **inside your DAG function**, and the DAG itself is instantiated at the end of the file.

---

### Step 7: (Optional) Add Visualization as a Final Task

You can optionally create a final Airflow task to:

* Generate a matplotlib plot from the `daily_weather` table.
* Save the figure as a PNG file or display it in the Airflow UI using XCom.

This would represent the **"Load"** part of the ETL — but in a more visual and insightful way.

---

### Step 8: Run Your Airflow Project

Once your DAG is ready:

1. Start the Airflow scheduler:

   ```bash
   airflow scheduler
   ```
2. Start the webserver:

   ```bash
   airflow webserver
   ```
3. Or start the both with single command:

   ```bash
   airflow standalone
   ```

4. Go to `http://localhost:8080`, find your DAG (`weather_dag`), and trigger it manually or wait for the schedule.

You can track the status, logs, and results of each task from the UI.

---

### Future Improvements

Once the base pipeline works, you can:

* Iterate over a list of cities using Airflow's `@task.group` or dynamic task mapping.
* Schedule hourly updates instead of daily.
* Use PostgreSQL for better scaling.
* Export results to a dashboard or cloud storage.

---

### Recap

You've now learned how to:

* Break a real-world ETL pipeline into Airflow tasks.
* Automate data fetching, transformation, and aggregation using a DAG.
* Use your existing Python code and wrap it in a modern orchestration tool.

Airflow takes your one-off scripts and turns them into **reliable, production-ready pipelines**.

---


### Submission guidelines

1. **GitHub Submission:**
  - In the subdirectory under the `datamonk-internship_projects` named `python_backend` on your GitHub account.
  - Push your code files, including the DAG file and all dependencies.
  - Upload screenshots of the DAG graph view from the Airflow UI, and also include screenshots of the task logs from the UI. - Push all changes to your GitHub repository.

2. **Screenshot Submission:**
  - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.