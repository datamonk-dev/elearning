
### Database Integration
So far, you’ve been working with in-memory data—great for learning, but not ideal when you want your app to remember things long-term.

Now it’s time to give your app a memory of its own by connecting it to a real database like SQLite or PostgreSQL. This is a big step toward building real-world apps—don’t worry, we’ll break it down and walk through it together.

> *Let’s turn your simple FastAPI app into something more powerful*

### Why Does Your App Need a Database?
Think of it this way:
Using in-memory storage is like writing notes on a whiteboard—helpful for now, but everything’s gone once the app stops running.

Databases are like notebooks—they store information safely and persistently.

In real-life apps—whether it’s a blog, an online store, or a messaging app—you need a way to:

- Save data permanently
- Query and filter data efficiently
- Scale to many users and records

A database makes all that possible.
>*Also checkout [FastAPI Docs](https://fastapi.tiangolo.com/tutorial/sql-databases/) if you want to know more about databases in FastAPI.*


### Choosing the Right Tools
**Database: SQLite or PostgreSQL**
- [**SQLite**](https://www.sqlite.org/docs.html) is a lightweight, file-based relational database system that doesn’t require a separate server to run. It stores all your data in a single .db file, making it perfect for small apps, testing, or learning SQL. Since it comes built into Python, it’s easy to use right out of the box. While it’s not ideal for large-scale apps, it's great for prototypes, local tools, and getting started with databases.

- [**PostgreSQL**](https://www.postgresql.org/docs/) is a powerful, open-source relational database system known for its reliability, speed, and feature-rich support for complex queries and data types. Unlike SQLite, it runs as a separate server and can handle large-scale applications with many users. It supports advanced features like JSON storage, indexing, and transactions. PostgreSQL is widely used in production environments by companies big and small.

We’ll start with SQLite to keep things simple.

### ORM: SQLModel or SQLAlchemy
Rather than writing raw SQL, we’ll use an ORM (Object Relational Mapper) to interact with our database using Python classes.

ORM (Object Relational Mapping) is a programming technique that lets developers interact with relational databases using objects in their code, rather than writing raw SQL queries.
It acts as a bridge between object-oriented programming (like classes and objects) and relational databases (like tables and rows), allowing you to perform operations like insert, update, delete, and query using familiar language constructs.
Instead of thinking in terms of tables and SQL, you work with classes and objects—making database access more intuitive, less error-prone, and often easier to maintain.

- [**SQLModel**](https://sqlmodel.tiangolo.com/): A modern ORM (Object Relational Mapper) built on top of SQLAlchemy and Pydantic. It lets you define your database models using clean Python classes, and automatically handles data validation, typing, and SQL table generation. It’s designed to work seamlessly with FastAPI, making it perfect for beginners and fast development. You get the best of both databases and Python with minimal setup.



- [**SQLAlchemy**](https://docs.sqlalchemy.org/): A powerful and flexible ORM for Python that helps you interact with databases using Python code instead of raw SQL. It supports both high-level ORM features and low-level SQL expressions, giving you full control when needed. While it has a steeper learning curve than SQLModel, it's widely used in the industry and incredibly versatile. Many large-scale applications rely on it behind the scenes.

Let’s go with SQLModel for now—it’s friendly, just like us!

### Step 1: Define Your Database Model
Let’s imagine you’re building a blog app.

Here’s how you define a Post model in SQLModel:

```python
from sqlmodel import SQLModel, Field
from typing import Optional

class Post(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    content: str
```
#### What’s happening here?
- `table=True` tells SQLModel this class represents a database table.
- `id` is the primary key and will auto-increment.
-You’re describing the structure of your `Post` table, all in Python!

<br>

### Step 2: Create the Database and Tables
You need a way to generate the database file and initialize your table.

```python
from sqlmodel import SQLModel, create_engine

sqlite_url = "sqlite:///blog.db"
engine = create_engine(sqlite_url)

def create_db():
    SQLModel.metadata.create_all(engine)
```
Run `create_db()` once to create your `blog.db` file and the post table inside it.
Boom—your app has a brain now!

<br>

### Step 3: Add Database CRUD
Let’s connect this model to your FastAPI routes.

First, set up a DB session dependency:
```python
from sqlmodel import Session
from fastapi import Depends

def get_session():
    with Session(engine) as session:
        yield session
```
Now, use that session in your endpoints:

```python
from fastapi import FastAPI
from typing import List

app = FastAPI()

@app.post("/posts/", response_model=Post)
def create_post(post: Post, session: Session = Depends(get_session)):
    session.add(post)
    session.commit()
    session.refresh(post)
    return post

@app.get("/posts/", response_model=List[Post])
def read_posts(session: Session = Depends(get_session)):
    posts = session.exec(select(Post)).all()
    return posts
```
#### What’s that `Depends(get_session)` doing?
That’s Dependency Injection! FastAPI takes care of creating and cleaning up the session for you. It’s like having an assistant who hands you a fresh database connection whenever you need one. Fancy!

<br>

### Refactoring Your In-Memory App
Now that you’ve seen how database models and sessions work, go back to your old in-memory app and refactor it to use SQLModel and SQLite.

Replace:

- Lists/dictionaries → SQLModel tables

- Manual data logic → session-based operations

This step transforms your app from a demo to a mini real-world product.

<br>

### Mini Task: Convert Your App to Use a Real Database
Take your existing Blog or To-Do app and:

1. Replace the data structures with SQLModel models.
2. Connect it to a SQLite database.
3. Update the routes to use real database sessions and queries.

Bonus: Add a /ping route that just returns “Database is working!” after a test query.

This is a major upgrade. Bragging rights unlocked.

<br>

### Conclusion: You’re Building Real Apps Now
Congrats! You’ve just connected your app to a real SQL database and used a modern Python ORM.

This is a skill every serious developer needs—and now, it’s yours.

Feeling stuck? That’s okay. Databases can be tricky at first, but you’re learning fast. Revisit this guide as needed, and keep experimenting.

You’ve got this! Each step makes you stronger.