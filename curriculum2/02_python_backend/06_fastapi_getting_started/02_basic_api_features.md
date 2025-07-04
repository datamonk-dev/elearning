<!-- 🔹 Module 2: Basic API Features + Project Structure
Build a small in-memory API (dict/list)

Handle POST, GET, PUT, DELETE

Use APIRouter to split routes

Setup folder structure (routes/, models/, main.py)
🛠️ Mini Project: To-Do / Blog app using in-memory list -->

### Basic API Features + Project Structure
Build full CRUD functionality, structure your project like a real developer, and understand what’s happening under the hood.

### Why This Module Matters

In Last Module, you created your first FastAPI endpoint. That’s huge!

Now in this Module , you're going to build a small but fully functional CRUD API — and structure it like a pro.

We’ll also help you answer questions like:
- What exactly are `GET`, `POST`, `PUT`, and `DELETE`?
- Why is structuring your code in folders a best practice?
- How does FastAPI handle requests and route them to functions?

You’ll not only build — you’ll understand *why* things work the way they do.


### What is a CRUD API?

**CRUD** stands for:
- **C**reate → Add new data (`POST`)
- **R**ead → Get existing data (`GET`)
- **U**pdate → Modify data (`PUT`)
- **D**elete → Remove data (`DELETE`)

These are the basic building blocks of most modern APIs — from Instagram posts to e-commerce products to todo tasks.

>Read this documentation to know more about [GET,POST,PUT,DELETE](https://medium.com/@9cv9official/what-are-get-post-put-patch-delete-a-walkthrough-with-javascripts-fetch-api-17be31755d28)

In this module, you'll build routes for all four.

### A Quick Look at HTTP Methods

When you interact with an API, you’re really sending a message over the internet — an HTTP request. Each request has a **method** that tells the server what you want to do.

Here are the four methods you'll use in this module:

| Method  | Use Case                       | Description |
|---------|--------------------------------|-------------|
| `GET`   | Get data                       | Used to fetch or read data from the server |
| `POST`  | Create something new           | Used to send data to the server (e.g., a new task) |
| `PUT`   | Update existing data           | Replaces or modifies an existing item |
| `DELETE`| Remove something permanently   | Deletes an item from the server |

<br>

### What is APIRouter and Why Use It?

Imagine trying to build an entire house in a single room. That’s what it’s like to write all your API routes in one file.

FastAPI gives you a handy tool called [`APIRouter`](https://fastapi.tiangolo.com/tutorial/bigger-applications/) that helps you:
- Split routes into different files
- Keep your code modular and readable
- Scale your app easily when it grows



### How things work?

Folder Structure:
```yaml
fastapi_router_demo/
├── main.py
├── routes/
│   ├── home.py
│   └── user.py
```
routes/home.py : Basic Home Router
```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def read_root():
    return {"message": "Welcome to the home page!"}

```
routes/user.py : Simple User Router
```python

from fastapi import APIRouter

router = APIRouter(prefix="/user", tags=["User"])

@router.get("/profile")
def get_user_profile():
    return {"username": "john_doe", "email": "john@example.com"}

@router.get("/settings")
def get_user_settings():
    return {"theme": "dark", "notifications": True}

```
main.py – Plug Routers into the App
```python
from fastapi import FastAPI
from routes import home, user

app = FastAPI(title="Router Demo App")

# Include routers
app.include_router(home.router)
app.include_router(user.router)

```
### What This Teaches
- APIRouter() is used to define routes separately from the main app
- .include_router() connects the sub-routers to the main FastAPI() app
- You can set prefixes (/user) and tags for grouping in docs
- This mimics real project structure — modular and clean
 **Run It**
```bash
uvicorn main:app --reload
```
Then try:

- GET / → home route
- GET /user/profile → user route
- GET /user/settings → another user route

Also visit http://localhost:8000/docs to see how the routes are grouped.




<br>

### Folder Structure — What Goes Where?
We’ll use `APIRouter` to keep your project clean and organized — just like professional apps do.
Professional-grade FastAPI apps don’t live in a single file. Here’s a basic folder layout that balances simplicity and structure:
```yaml
fastapi_todo/
│
├── main.py # App entry point
├── models/
│ └── todo_model.py # Pydantic models for request/response structure
├── routes/
│ └── todo_route.py # All your endpoints live here

```
Why this matters:
If your app grows later — maybe it includes login, users, blogs, etc. — you can just keep adding new folders and routers.



### What You'll Build: In-Memory To-Do App

You’ll build a small app that lets you:
- Add a task
- View all tasks
- Edit a task
- Delete a task

We’ll use a Python list (`[]`) to temporarily store tasks — like a tiny database.

This keeps it simple while helping you understand how **routing**, **models**, and **project structure** come together.



### Try This Out!

Here are some small challenges to reinforce what you’ve learned:

1. Add a new field (`due_date`) to your task model and update the logic to handle it.
2. Create a `GET /todos/completed` endpoint that returns only completed tasks.
3. Try changing the `PUT` route to update only the title or completed status — not both.
4. Move your `todo_list` into a separate `data.py` file and import it into the route file.

### You're Doing Great

You just learned how to:

- Use all 4 main HTTP methods
- Build clean, modular routes using `APIRouter`
- Organize your project for real-world scale
- Build your first complete feature (the To-Do app)

Not bad at all for one module.

In the next module, we’ll connect this same app to a real database — so your tasks don’t disappear every time the server restarts.



