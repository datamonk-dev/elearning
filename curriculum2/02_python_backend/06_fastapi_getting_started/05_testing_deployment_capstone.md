### Testing, Deployment & Capstone

Welcome to the final module of your FastAPI journey!

You’ve learned a lot—building routes, working with databases, adding authentication, handling file uploads. Now, it’s time to learn how to test, deploy, and wrap up your project like a professional. This is the exciting part where you’ll see your API go live and become usable by real people (or other apps)!

Don’t worry if things feel a bit advanced here—it’s totally normal. Just like assembling IKEA furniture, we’ll go one step at a time, and everything will click together.

---

### Testing Your FastAPI App with pytest + TestClient

**Testing in software development:**
Testing means verifying that your code behaves the way you expect it to. It helps you catch bugs early and ensures your features continue to work as your app grows. Reliable testing gives you the confidence to make changes without breaking things.

**pytest:**
pytest is a powerful testing framework for Python that allows you to write simple test functions using plain Python syntax. It automatically discovers test files, runs your tests, and shows results in a clean and readable format. It’s widely used in both small scripts and large applications.

**TestClient:**
TestClient is a FastAPI utility that lets you test your API routes without actually starting the server. It mimics HTTP requests, allowing you to simulate real-world usage scenarios in your tests. This makes it perfect for automated, repeatable tests.

**Real-world analogy:**
If your API were a restaurant, TestClient is like a food critic who tries out the menu behind closed doors before the grand opening.

**Example:**
Say your app has a home route that returns `{"message": "Hello, world!"}`. You can write a test to check this response:

1. Import `TestClient` from FastAPI
2. Write a test function that sends a GET request to `/`
3. Check that the status is 200 and the response content is correct

Then run `pytest` from your terminal to verify that everything works.

---

### Managing Environment Variables with .env

**Environment variable:**
An environment variable is a configurable value stored outside your source code. It allows you to manage secrets or environment-specific settings, like database URLs, without hardcoding them. This makes your code safer and more flexible.

**.env file:**
A `.env` file is a simple text file where you store environment variables in key=value pairs. These variables are loaded at runtime, typically using the `python-dotenv` package. Keeping sensitive data in `.env` files helps avoid accidentally leaking them in public code repositories.

**Real-world analogy:**
Think of `.env` like a secret recipe card hidden in your kitchen drawer. Your app can peek at the recipe when needed, but you don’t publish it online.

**How to use it:**

- Install `python-dotenv`
- Create a `.env` file with entries like `DATABASE_URL=...`
- Load the file in your Python code using `load_dotenv()`
- Access variables with `os.getenv("DATABASE_URL")`

---

###  Deploying to the Cloud (EC2 or Docker)

**Deployment** means hosting your application on a server so others can access it. You’re taking your app from your local machine and making it live on the internet—just like real-world APIs.

---
### Option 1: EC2 (with `uv` and FastAPI)

**Amazon EC2** gives you a virtual machine in the cloud that you fully control. It's ideal for learning server setup and running Python apps in a real environment.

#### Steps:

```bash
# 1. SSH into your EC2 instance
ssh ubuntu@<your-ec2-ip>

# 2. Install system dependencies
sudo apt update
curl -Ls https://astral.sh/uv/install.sh | sh

# 3. Clone your FastAPI app
git clone https://github.com/yourusername/your-fastapi-app.git
cd your-fastapi-app

# 4. Use uv to manage virtual environment
uv venv
source .venv/bin/activate

# 5. Install FastAPI + Uvicorn
uv add fastapi uvicorn

# 6. Run your app
uvicorn main:app --host 0.0.0.0 --port 8000
```

> Make sure port `8000` is open in your EC2 security group.

---

### Option 2: Docker (Containerized Deployment)

**Docker** lets you package your app, environment, and all dependencies into a portable container. This is great for consistency and automation in any cloud or dev machine.

#### 📄 `Dockerfile`

```Dockerfile
# Start from an official Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Set env vars for uv behavior
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy
ENV PATH="/app/.venv/bin:$PATH"

# Install curl and install uv manually
RUN apt-get update && \
    apt-get install -y curl && \
    curl -Ls https://astral.sh/uv/install.sh | bash && \
    apt-get remove --purge -y curl && \
    rm -rf /var/lib/apt/lists/*

# Copy project files
COPY . .

# Optionally use pyproject.toml + uv.lock (if present)
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev || \
    uv add fastapi uvicorn

# Default command: run the FastAPI app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 🛠️ Build & Run

```bash
# Build the Docker image
docker build -t fastapi-app .

# Run the container
docker run -d -p 8000:8000 fastapi-app
```

---

### Real-world Analogy: Why Docker?

Docker is like putting your app in a **portable suitcase** that has everything it needs—your app, Python, FastAPI, and all dependencies—so it runs the same **anywhere**.

> Works on local dev, EC2, or any cloud provider—**no "it works on my machine" excuses.**

---

### Clean Up: Project Structure & Best Practices

**Cleaning your codebase:**
Cleaning means organizing your files and code for readability and maintainability. It ensures your project is easy to understand, debug, and extend. It’s the last polish before sharing your work with the world.

### Tips
- Organize your app into folders like `routes/`, `models/`, `services/`
- Store secrets and settings in `.env`
- Remove unnecessary `print()` statements
- Use a code formatter like `ruff` for consistency
- Add a clear `README.md` with setup and usage instructions

**Logging over print():**
Logging provides structured and flexible ways to monitor your application. You can log information at different levels (info, warning, error) and save logs to files for later analysis. It’s much more powerful than using `print()` for debugging.

---

### Final Capstone Project

Time to bring it all together. Build a full project that includes:

- Full CRUD (Create, Read, Update, Delete) operations
- User authentication using JWT or OAuth2
- A database (SQLite or PostgreSQL)
- File upload functionality
- Deployment to Render or Railway (or Docker!)

You’re essentially building a complete, cloud-hosted API—exactly what real devs do!

