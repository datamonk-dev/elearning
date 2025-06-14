# Advanced Features + File Uploads in FastAPI
Welcome! you’re really leveling up now!
By this point, you've built routes, talked to databases, and even handled authentication. Now, it’s time to explore some powerful features that take your app from “pretty cool” to production-ready awesome.

In this module, we’ll gently walk through how to:

- Upload files (like profile pictures!)
- Serve static files (like PDFs or images)
- Run background tasks (like logging or sending emails)
- And as a cherry on top, we’ll sprinkle in filtering, pagination, and search basics!

Don’t worry — it’s not as hard as it sounds. By the end, you’ll have tools that real-world apps use all the time.

## Upload Files with `UploadFile`
Imagine you’re building a social app. People want to upload their profile pictures, right? FastAPI makes this super easy with a special class called UploadFile.

## What’s `UploadFile`?
Think of it like a helpful assistant who grabs the uploaded file and stores it temporarily in memory (or disk) so you can process it later — all without crashing your server!

### Example: Upload a Resume (PDF)
```python
from fastapi import FastAPI, File, UploadFile

app = FastAPI()

@app.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):
    with open(f"resumes/{file.filename}", "wb") as f:
        content = await file.read()
        f.write(content)
    return {"filename": file.filename, "message": "Resume uploaded successfully!"}
```
### What’s going on ?
- UploadFile gives you handy access to .filename, .read(), and other helpful methods.
- await file.read() loads the file content asynchronously — so your app stays smooth and fast even during uploads.
- The with open(...) block saves the resume into a folder on your server.
- We return a success message and the uploaded file’s name — nice and simple!

**Real-life use:** Uploading resumes, images, invoices — anything users want to send your way.

## Serve Static Files (Like Docs or Images)
Let’s say your app has a folder full of PDFs or images that users need to access. You can make them available using FastAPI’s StaticFiles.

### Example: Serve a Static Directory
```python
from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")
```
Now if you have a file static/manual.pdf, you can open it from:

```bash
http://localhost:8000/static/manual.pdf
```
>Tip: Great for serving help docs, logo images, or marketing materials.

## Add Background Tasks with BackgroundTasks
What if you want to log user activity, send a confirmation email, or generate a report — but you don’t want to make the user wait for it?

Enter: BackgroundTasks.

### Example: Simulate Sending a Welcome Email
```python
from fastapi import FastAPI, BackgroundTasks

app = FastAPI()

def send_welcome_email(email: str):
    with open("email_logs.txt", "a") as log:
        log.write(f"Sent welcome email to: {email}\n")

@app.post("/register/")
async def register_user(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_welcome_email, email)
    return {"message": f"User registered! A welcome email will be sent to {email}."}
```
This returns immediately — the user doesn’t wait! Perfect for non-urgent tasks.This sends the response instantly — the email task runs quietly in the background. Great for follow-ups that don’t need to delay the user!

## Bonus: Filtering, Pagination, and Search (Optional but Useful!)
When you build dashboards or list views, showing everything at once can overwhelm users (and your server!).

Let’s break down some common ways to make lists smarter:

- **Filtering:** Show only items that match a query (e.g., /products?category=books)
- **Pagination:** Break data into pages (e.g., /products?page=2&limit=10)
- **Search:** Keyword-based lookup (e.g., /users?search=alice)

We won’t go super deep here — just know that you can easily accept query parameters and use them in your DB calls.

```python
@app.get("/items/")
def get_items(skip: int = 0, limit: int = 10, q: str = None):
    # Use skip, limit, and q in your DB logic
    return {"skip": skip, "limit": limit, "query": q}
```
This is a nice stepping stone for building APIs like real marketplaces or admin dashboards.

## Mini Tasks
Let’s put theory into practice:

### 1. Upload a Profile Picture
Create an `/upload-pic/` route that accepts an image and saves it to a folder named `profile_pics/`.

### 2. Add a Background Logging Task
Log every upload in a file called `upload_logs.txt` using BackgroundTasks.

Stretch Goal: Add a timestamp or user ID to the log!



## You’ve Got This!
That was a lot — but you’re crushing it! These advanced features might feel tricky at first, but they’re the bread and butter of real-world web development.

Keep experimenting, breaking things, fixing them again — that’s how real devs grow.

*“Every big app you admire started with tiny routes and simple ideas — just like yours.”*
