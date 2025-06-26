# FastAPI Kickoff + Core Concepts

Hey there! Welcome to your very first module on FastAPI! If you’ve ever wondered *how APIs actually work* behind the scenes or wanted to create one yourself from scratch—this is where the magic begins.
FastAPI is like your friendly, super-efficient Python buddy that *loves* clean code, smart features, and doing things fast. And don’t worry if you’ve never worked with APIs before—we’ll take it slow, step-by-step.
You’re about to write your first real web app, complete with automatic documentation and data validation. Sounds impressive? That’s because *you’re about to be impressive.*


## What is FastAPI (and why should I care?)

Let’s break it down:

### FastAPI is…

- A **Python web framework** for building **APIs** (like those used by your favorite apps—think Instagram, Zomato, or PayTM).
- Designed for speed, clarity, and developer productivity.
- Built on **ASGI** (Asynchronous Server Gateway Interface) and supports both **sync** and **async** code.
> Curious about the difference between **sync** and **async** code? Don’t worry—we’ve got you covered! Jump into [this guide on asynchronous vs synchronous programming](https://www.mendix.com/blog/asynchronous-vs-synchronous-programming/#asynchronous-vs-synchronous-programming) to learn how they work and why they matter in FastAPI.

Think of FastAPI as the Python equivalent of a smart assistant. You give it instructions with Python code, and it handles the boring parts like:

- Input validation
- API docs
- Handling errors
- Converting data types

### Why FastAPI stands out

- **Fast**: Thanks to `async`, it’s one of the fastest frameworks out there.
- **Typed**: You use Python type hints (like `name: str`), and FastAPI turns them into powerful validators.
- **Auto-generated Docs**: You get an interactive Swagger UI *without writing a line of HTML or JavaScript*!
- **Production-ready**: It scales well for small and large apps.

### Comparison Table

| Feature            | FastAPI          | Flask            | Django          |
|--------------------|-------------------|--------------------|-------------------|
| Async Support      | Built-in         |  Manual           |  Limited        |
| Speed              | Blazing Fast     |  Slower           |  Moderate       |
| Type Hint Support  | Yes!             |  Partial          |  Minimal        |
| Request Validation | Automatic        |  Manual           |  With forms      |
| Auto Documentation | Yes (Swagger)    |  No               |  With plugins   |




<br>

##  Installation: FastAPI + Uvicorn (Ubuntu with uv)

We’ll install two packages:

- [**FastAPI**](https://fastapi.tiangolo.com/learn/): the main framework.
- [**Uvicorn**](https://www.uvicorn.org/): a lightning-fast ASGI server that runs your FastAPI app.

### Installation Steps

```bash
curl -Ls https://astral.sh/uv/install.sh | sh
uv venv
source .venv/bin.activate
uv add fastapi uvicorn
```
<br>

## Create Your First API (GET & POST)

### What is a GET Request?
A GET request is used to fetch data from the server.
Think of it like reading information — you're asking the server: “Hey, give me this!”
Real-life analogy: Like reading a menu at a restaurant — you're not changing anything, just looking.
In FastAPI:
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/greet")
def greet_user(name: str):
    return {"message": f"Hello, {name}!"}
```
Try visiting: http://localhost:8000/greet?name=Rahul

It returns:

```json
{"message": "Hello, Rahul!"}
```
### What is a POST Request?
A POST request is used to send data to the server (usually to create something new).
Think of it like submitting a form — you're giving the server something to process/store.
Real-life analogy: Like placing an order at a restaurant — you're giving the chef instructions.

In FastAPI:
```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

@app.post("/register")
def register_user(user: User):
    return {"message": f"User {user.name} (age {user.age}) registered successfully!"}
```
Use Swagger UI to test: http://localhost:8000/docs

Sample input:

```json
{
  "name": "Keshav",
  "age": 20
}
```
It returns:

```json
{
  "message": "User Keshav (age 20) registered successfully!"
}
```
Let's get your hands dirty with some real code.

Create a new file called `main.py` and paste this in:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}
```

Then run the server:

```bash
uvicorn main:app --reload
```

Go to: [http://127.0.0.1:8000](http://127.0.0.1:8000)

Now go to: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

###  Adding a POST route

```python
@app.post("/greet")
def greet_user(name: str):
    return {"message": f"Hello, {name}!"}
```

Try it out in the Swagger docs or with this `curl` command:

```bash
curl -X POST "http://127.0.0.1:8000/greet?name=Alex"
```
<br>

## Path & Query Parameters

When you build an API, you’re basically saying:
“Hey user, give me some info, and I’ll do something cool with it.”
That info often comes through path parameters and query parameters.

Let’s explore what they are, when to use each, and how they work in FastAPI.
And yes—expect some pizza analogies.

### What Are Path Parameters?
Imagine you’re ordering a pizza online, and your URL looks like this:

```bash
/order/42
This means: “Get me the details for the pizza order with ID 42.”
```
This 42 is a path parameter—it’s a required part of the URL path.

### How to define a path parameter
```python
@app.get("/order/{order_id}")
def get_order(order_id: int):
    return {"order_id": order_id}
```
The **{order_id}** in the URL maps directly to the function parameter.

FastAPI automatically converts the type (like to int) and gives you helpful errors if the user gives something invalid (like /order/hello).

### Bonus: Add data validation
You can even add conditions:

```python
from fastapi import Path

@app.get("/items/{item_id}")
#here ge and le stands for greater than equal to and less than equal to
def read_item(item_id: int = Path(..., ge=1, le=1000)):
    return {"item_id": item_id}
```
This means: item_id must be between 1 and 1000.

>Tip: Use path parameters for identifiers, like

```bash
/users/{user_id}, /products/{sku}, etc.
```

### What Are Query Parameters?
Let’s go back to our pizza shop
Now you want to filter orders based on status:

```bash
/orders?status=delivered
```
Everything after the **?** is a query parameter and are devided by **&**.
They’re optional by default
You can have multiple in one URL, like: /orders?**status=delivered**&**sort=latest**

### How to define query parameters
```python
@app.get("/orders")
def list_orders(status: str = "pending", sort: str = "newest"):
    return {"status": status, "sort": sort}
```
This will return the provided values or use defaults if not given.
So /orders returns: {"status": "pending", "sort": "newest"}
/orders?status=cancelled overrides just the status.

### Required query parameters
Want to force users to include a query?

```python
from fastapi import Query

@app.get("/search")
def search_items(keyword: str = Query(..., min_length=3)):
    return {"search": keyword}
```
The ... means it’s required. If the user skips ?keyword=, they’ll get a friendly error!

---
<br>

### Use Both Together!
You can absolutely mix both in one route.

```python
@app.get("/users/{user_id}/orders")
def get_user_orders(user_id: int, status: str = "all"):
    return {"user_id": user_id, "status_filter": status}
```
Try:

```bash
/users/101/orders?status=shipped
```
### Type Conversion Behind the Scenes
FastAPI uses Python type hints to:
- Convert strings from the URL to int, float, etc.
- Validate them (e.g., rejecting /items/abc if item_id: int)
- Auto-document them in /docs with helpful descriptions and constraints.

So this:

```python
@app.get("/profile/{age}")
def check_age(age: int):
    return {"age": age}
```
Automatically creates:
- Input validation
- Docs
- Error handling if input is invalid

You write clean code, and FastAPI does the heavy lifting.

### Optional Advanced Features
Default values
Lists in query: ?tags=python&tags=fastapi

```python
@app.get("/search-by-tags")
def search(tags: list[str] = Query(default=[])):
    return {"tags": tags}
```
Try:
```bash
/search-by-tags?tags=python&tags=api
```
<br>

## What Is a Pydantic Model (and Why Should You Care?)
Imagine you're building a form where users can sign up with their name, email, and password. You want to make sure:
- The name is a string
- The email looks like an email
- The password isn’t empty

Instead of writing tons of if statements to check all that…
Pydantic models do it for you **Automatically**.
Pydantic is a Python library that helps you define and validate data using Python type hints.
And the best part? FastAPI is built to work seamlessly with it.
Think of Pydantic as a super-smart gatekeeper for your API—only allowing clean, valid data through.

## Pydantic vs Dataclasses

### pydantic

```python
from pydantic import BaseModel, Field

class User(BaseModel):
    id: int
    name: str = Field(min_length=3)
    age: int

user = User(id="1", name="Alice", age="30")
print(user)
```
✔️ Automatically parses strings to correct types and validates fields.

### Dataclasses

```python
from dataclasses import dataclass

@dataclass
class User:
    id: int
    name: str
    age: int

user = User(id="1", name="Alice", age="30")  # ❌ TypeError in strict use
```
❌ No parsing or validation — types are not enforced at runtime.


## How Pydantic Works in FastAPI
Let’s say you’re creating a /register route that accepts JSON data like:

```python
#json format data
{
  "username": "keshav123",
  "email": "keshav@example.com",
  "password": "secret123"
}
```
Here’s how you’d use a Pydantic model to define and validate that data:

```python
from pydantic import BaseModel, EmailStr

class RegisterUser(BaseModel):
    username: str
    email: EmailStr
    password: str
```
Now use it in your FastAPI route:

```python
from fastapi import FastAPI

app = FastAPI()

@app.post("/register")
def register(user: RegisterUser):
    return {"message": f"Welcome, {user.username}!"}
```
FastAPI will:
- Make sure email is a real email format
- Check that username is a string
- Validate the request body automatically
- Show it all beautifully in the Swagger docs (/docs)

### Why Developers Love Pydantic
- Automatic error messages when input is wrong
- Cleaner code without repetitive checks
- Data parsing: converts types for you (e.g., "42" becomes 42)
- Works great with editors (type hints, autocompletion!)

>>*"learn more about Pydantic and BaseModels from [pydantic official documentation](https://docs.pydantic.dev/latest/concepts/models/)"*

<br>

## Mini Tasks: Practice What You’ve Learned

### Hello User API

```python
@app.get("/hello")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}
```

### BMI Calculator

```python
class BMIRequest(BaseModel):
    weight: float
    height: float

@app.post("/bmi")
def calculate_bmi(data: BMIRequest):
    bmi = data.weight / (data.height ** 2)
    return {"bmi": round(bmi, 2)}
```

### Register User with Validation

```python
from pydantic import BaseModel, EmailStr

class RegisterModel(BaseModel):
    username: str
    email: EmailStr
    password: str

@app.post("/register")
def register(user: RegisterModel):
    return {"msg": f"{user.username} registered!"}
```

<br>

## Also Try These Out!

1. **Create a greeting API** that accepts name as a query parameter and returns a custom message.
2. **Build a calculator**: Create a POST route that receives two numbers and an operator (`+`, `-`, `*`, `/`) and returns the result.
3. **User info fetcher**: Make a path parameter API like `/user/123` that returns a mock profile for that user ID.
4. **Mini notes app**: Use a Pydantic model to accept a title and body. Return a formatted note as a response.

<br>

## Wrapping Up: You’ve Got This!

You’ve now learned how to:

- Set up and run a FastAPI project
- Create GET and POST routes
- Use path and query parameters
- Validate data using Pydantic

You’re on your way to building apps that can power websites, mobile apps, IoT devices, and more. Keep going—you’re doing amazing.
