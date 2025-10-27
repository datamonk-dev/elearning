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
  * `SQLDatabase` – Reads schema, introspects tables(https://python.langchain.com/docs/integrations/tools/sql_database/)
  * `SQLDatabaseChain` – Combines an LLM with the database(https://python.langchain.com/api_reference/experimental/sql/langchain_experimental.sql.base.SQLDatabaseChain.html)
* **LLM** → Generates SQL queries from natural language 
* **Vector Database**→Use Vector Embeddings for efficient search in sql query(Optional).
* **Application Layer** → CLI / Streamlit / FastAPI interface
* **Streamlit**->can use streamlit graph and charts components(Read from documentation)

### Your Task
```
Build an app where people can ask questions in plain English (or any natural language) to a database. The app will use LangChain to turn those questions into SQL queries, run them on the database, and then show the results.
```
### Hint
```
Database Setup

Think: How can I create a SQLite database with a students table and some sample data?

Hint: You can use Python’s sqlite3 module.

Example fields: id, name, age, grade.

Natural Language → SQL Conversion

Think: How can I use a language model to generate SQL queries from English text?

Hint: Look into LangChain and Hugging Face models.

Question: What is the difference between create_sql_query_chain (only generates SQL) and SQLDatabaseChain (generates + executes)?

Connecting to the Database

Think: How can my program connect to SQLite and execute a query?

Hint: LangChain has SQLDatabase.from_uri("sqlite:///students.db").

Handling Model Output

Think: What if the model outputs extra text like "SQLQuery:" or explanation along with the query?

Hint: You might need to extract only the SQL part before running it.

Challenge: How would you clean the text?

End-to-End Chain

Think: How can I combine LLM + SQL execution into one pipeline?

Hint: Explore SQLDatabaseChain from langchain_experimental.sql.

Testing

Think: How can I verify my SQL queries are correct?

Hint: Try asking:

“List all students older than 20”

“Count how many students got grade A”

“Show names of students with grade B”
```
### Submission Guidelines

#### GitHub Submission

  * **Your Task:** Take the screenshots of the chats of the three question given above.
  * **Project Upload:** Push the **entire project directory** and **screenshots** to your GitHub repository.
  * **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

#### Screenshot Submission

  * If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
  * If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.