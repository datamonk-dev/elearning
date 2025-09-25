# Text-to-SQL Project with LangChain

## 1. What is Text-to-SQL?

Text-to-SQL means converting natural language queries (like "Show me the top 5 customers who spent the most money") into SQL queries (like `SELECT first_name, last_name, total_spent FROM customers ORDER BY total_spent DESC LIMIT 5;`).

This allows non-technical users to interact with databases without writing SQL themselves.

## 2. Why LangChain for Text-to-SQL?

LangChain provides:

* **Database Connectors** (`SQLDatabase`) to read schema automatically
* **Chains** (`SQLDatabaseChain`) to combine LLMs with SQL execution  
* **Prompt Engineering** utilities so the model knows how to query safely

Instead of manually instructing the LLM about your schema, LangChain can auto-feed schema details to it.

## 3. Architecture

Here's the pipeline:

```
User Query (Natural Language)
         |
         v
   LangChain Prompt
         |
         v
   LLM (e.g., GPT-3.5 / GPT-4 / HuggingFace)
         |
   Generates SQL Query
         |
         v
SQLDatabaseChain → Executes Query
         |
         v
  Returns Results (Human Readable)
         |
        Streamlit(for UI)
```

## 4. Core Components

* **Database** → The source of truth (SQLite, PostgreSQL, MySQL)
* **LangChain SQL Tools:**
  * `SQLDatabase` – Reads schema, introspects tables
  * `SQLDatabaseChain` – Combines an LLM with the database
* **LLM** → Generates SQL queries from natural language 
* **Application Layer** → CLI / Streamlit / FastAPI interface
* **Streamlit**->can use streamlit graph and charts components(Read from documentation)

### Your Task
```
Build an app where people can ask questions in plain English (or any natural language) to a database. The app will use LangChain to turn those questions into SQL queries, run them on the database, and then show the results.
```

### Submission Guidelines

#### GitHub Submission

  * **Your Task:** Take the screenshots of the chats of the three question given above.
  * **Project Upload:** Push the **entire project directory** and **screenshots** to your GitHub repository.
  * **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

#### Screenshot Submission

  * If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
  * If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.