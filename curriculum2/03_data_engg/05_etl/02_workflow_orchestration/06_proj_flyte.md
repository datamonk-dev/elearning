#  Weather Data Pipeline with Flyte

This project is a complete Flyte-based workflow orchestration system to fetch, process, and aggregate weather data using WeatherAPI. It demonstrates a clean, task-centric architecture powered by containers and reproducible environments.

---

> **For local setup follow this guide - [Installation](https://www.union.ai/docs/flyte/user-guide/getting-started/local-setup/)**

###  Project Structure

```
weather_flyte_project/
├── data.db                       # SQLite database storing weather data
├── main_wf.py                    # Main Flyte workflow definition and tasks
├── pyproject.toml                # Project metadata and dependencies
├── uv.lock                       # Lock file for reproducibility
├── utils/                        # Business logic modules. It is not mandatory but it's good to keep the resources spererate.
│   ├── tables.py                 # Table creation logic
│   ├── weather_utils.py          # Fetch hourly weather from API
│   ├── daily_weather.py          # Daily weather aggregation logic
│   ├── global_weather.py         # Global average calculation
└── .env                          # Must contain FLYTE_IMAGE_REGISTRY env variable
```

---

### Key Concepts

Flyte separates your pipeline into **tasks** and **workflows**, with full support for containerized execution.

Learn more:

* Flyte Introduction: [https://docs.flyte.org/en/latest/concepts/basics.html](https://docs.flyte.org/en/latest/concepts/basics.html)

---

### Workflow Breakdown (`main_wf.py`)

> [A must read before starting this project](https://www.union.ai/docs/flyte/user-guide/getting-started/understanding-the-code/)

#### ImageSpec

```python
image_spec = fl.ImageSpec(
    name="weather-pipeline",
    requirements="uv.lock",
    registry=os.environ['FLYTE_IMAGE_REGISTRY']
)
```

This defines the container environment for Flyte to use when executing tasks.

**Important:**
You must define the `FLYTE_IMAGE_REGISTRY` variable in your `.env` file or environment. Example:

```env
FLYTE_IMAGE_REGISTRY=ghcr.io/your-docker-username/weather-pipeline
```

---

#### Tasks

1. `setup_database`

```python
@fl.task()
def setup_database():
    create_table()
```

Initializes the required database tables (`weather`, `daily_weather`, `global_weather`).

* [Read more on tasks]](https://www.union.ai/docs/flyte/user-guide/core-concepts/tasks/)

2. `fetch_weather`

```python
@fl.task()
def fetch_weather(city: str, date: str):
    fetch_and_store_weather(city, date)
```

Fetches hourly weather data from WeatherAPI and stores it into the `weather` table.

3. `fetch_daily_weather`

```python
@fl.task()
def fetch_daily_weather(city: str):
    fetch_day_average(city)
```

Aggregates hourly data to calculate daily average temperature and humidity.

4. `global_weather`

```python
@fl.task()
def global_weather(city: str):
    fetch_global_average(city.title())
```

Computes global average weather data across multiple cities and stores in `global_weather`.

---

#### Workflow

```python
@fl.workflow
def wf(city: str='Noida', date: str='2025-01-17') -> typing.Tuple[str, int]: ## make sure to import typing
    setup_database()
    fetch_weather(city, date)
    fetch_daily_weather(city)
    global_weather(city)
    return f"Workflow executed successfully for {city} on {date}", 0
```

This is your orchestrator: it defines the sequence of tasks.

* [Learn More about Workflow](https://www.union.ai/docs/flyte/user-guide/core-concepts/workflows/standard-workflows/)

---

### pyproject.toml

```toml
[project]
name = "flyte-simple"
version = "0.1.0"
description = "A simple Flyte project"
readme = "README.md"
requires-python = ">=3.9,<3.13"
dependencies = ["flytekit"]
```

Defines your project’s Python environment and dependencies. To install:

```bash
uv pip install -r uv.lock
```
> [Again refer this link to understand about this file](https://www.union.ai/docs/flyte/user-guide/getting-started/understanding-the-code/)
---

### Utilities Overview (`utils/`)

| File                | Purpose                                        |
| ------------------- | ---------------------------------------------- |
| `tables.py`         | Creates required tables in `data.db`           |
| `weather_utils.py`  | Calls WeatherAPI and inserts hourly data       |
| `daily_weather.py`  | Aggregates hourly data into `daily_weather`    |
| `global_weather.py` | Aggregates across cities into `global_weather` |
| `hourly_weather.py` | Handles hourly-level inserts                   |

---

### Running the Pipeline

1. **Add `.env` with your weather API:**

2. **Set the Registry with your docker username**
```bash
 export FLYTE_IMAGE_REGISTRY=docker.io/your_docker_username
```
2. **Ensure Docker is running.** Flyte needs Docker to build and push images.

3. **Run the workflow locally**:

> Refer this [docs](https://www.union.ai/docs/flyte/user-guide/getting-started/running-your-workflow/) to know about running the pipeline

```bash
python main_wf.py
```

---

### Submission guidelines

1. **GitHub Submission:**
  - In the subdirectory under the `datamonk-internship_projects` named `python_backend` on your GitHub account.
  - Push your code files including the main file and its dependenices .py file.


2. **Screenshot Submission:**
  - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.