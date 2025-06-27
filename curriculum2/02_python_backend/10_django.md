
# Getting Started with Django: Your First Web App Journey

## Setting Up Django with `uv` (The Modern Way!)

Let’s talk about `uv` for a second. If you’ve used `pip` before, think of `uv` as pip’s faster, cooler cousin. It’s like upgrading from a bicycle to a motorcycle—same destination, way faster!

### Installing `uv`

If you don’t have `uv` installed yet, here’s how:

```bash
# macOS and Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.sh | iex"
```

### Creating Your First Django Project

Let’s build your project step by step:

```bash
# Make a project folder
mkdir my-django-blog
cd my-django-blog

# Initialize a modern Python project
uv init

# Add Django
uv add django

# Set up the Django project structure
uv run django-admin startproject blog_project .

# Create your first app (a feature module)
uv run python manage.py startapp blog
```

> Don’t stress about the number of commands—each one plays a small role. You’ll get the hang of it quickly!

### Understanding the Project Structure

Here’s what your project should now look like:

```
my-django-blog/
├── blog/              # Your first app
│   ├── models.py      # Data definitions
│   ├── views.py       # Logic goes here
│   └── ...            # More Django magic
├── blog_project/      # Project-level config
│   ├── settings.py    # App settings
│   ├── urls.py        # URL routing
│   └── ...
├── manage.py          # Django command center
└── pyproject.toml     # `uv` configuration
```

Think of it like organizing your workspace: clear labels, tidy compartments!

---

## Running the Server for the First Time

Let’s make sure everything works:

```bash
# Set up the database
uv run python manage.py migrate

# Start the development server
uv run python manage.py runserver
```

Open your browser to `http://127.0.0.1:8000` and you should see Django’s “Congratulations!” page. 

---

## Django’s Admin Panel — Built-In CMS

This is where Django *really* flexes. Its admin panel is like having a full content management system (CMS) included by default.

### Create a Superuser

Let’s make an admin account:

```bash
uv run python manage.py createsuperuser
```

Enter a username, email, and password (this is just for your local dev).

### Define Your First Model

Open `blog/models.py` and add:

```python
from django.db import models
from django.contrib.auth.models import User

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
```

> Models are like blueprints for your database tables.

###  Register the Model with the Admin

In `blog/admin.py`, register your model so it shows up in the admin panel:

```python
from django.contrib import admin
from .models import BlogPost

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_at']
    list_filter = ['created_at', 'author']
    search_fields = ['title', 'content']
```

### Make and Apply Migrations

When you change models, tell Django like this:

```bash
uv run python manage.py makemigrations
uv run python manage.py migrate
```

>  Think of migrations as version control for your database structure.

###  Access the Admin Panel

Start the server again:

```bash
uv run python manage.py runserver
```

Then visit `http://127.0.0.1:8000/admin` and log in. Welcome to your personal CMS!

You can:

* Add blog posts
* Edit content
* Use filters and search
* Do all this without writing HTML or JS!

---

## Django vs FastAPI 

You’ve just built something awesome with Django. Now let’s take a step back and compare it with FastAPI, another modern Python web framework.

###  Key Differences

| Feature           | Django                       | FastAPI                      |
| ----------------- | ---------------------------- | ---------------------------- |
| **Philosophy**    | Batteries included           | Lightweight and fast         |
| **Admin Panel**   | Built-in, full CMS           | Must build or add separately |
| **Database ORM**  | Built-in                     | Optional (you choose)        |
| **Routing**       | `urls.py` and views          | Function decorators          |
| **Best Use Case** | Web apps, content-rich sites | APIs, async microservices    |

### Reflective Exercise

Think about:

1. How easy was it to get a CMS with Django?
2. How might FastAPI be better for async APIs or mobile apps?
3. Which felt more beginner-friendly?
4. When might *you* use one over the other?
---

## Try This Out!

Let’s cement what you’ve learned with some fun challenges:

### 1. Customize Your Admin Interface

**Goal**: Improve admin usability
**Do**:

* Add `date_hierarchy`, `readonly_fields`, and `list_editable`
* Add a custom action like “Mark as Published”

### 2. Create a `Category` Model

**Goal**: Practice model relationships
**Do**:

* Create a `Category` model
* Add it as a foreign key to `BlogPost`
* Register it in admin and use categories in your posts

### 3. Add a Blog View and Template

**Goal**: Render data on a web page
**Do**:

* Use Django’s `ListView`
* Add a route in `urls.py`
* Create a basic HTML template to display posts

### 4. Benchmark `uv` vs `pip`

**Goal**: Understand performance
**Do**:

* Time installing Django using `uv add django`
* Then compare with `pip install django`
* Try larger packages like `pandas` and compare

### 5. Recreate a Feature in FastAPI

**Goal**: Understand framework trade-offs
**Do**:

* Install FastAPI + Uvicorn
* Create a blog listing endpoint
* Access docs at `/docs` and compare the developer experience

---

## Final Words

You’ve just unlocked the door to the Django world. Keep going! The more you build, the more it’ll all click.

Explore more:

* [Django Docs](https://docs.djangoproject.com/)
* [Official Tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/)
* [Django Discord](https://discord.gg/xcRH6mN4fa)
* [r/django on Reddit](https://reddit.com/r/django)

---


