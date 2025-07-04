### MVT Architecture & Templating: A Beginner's Journey

### What Is MVT Architecture?

MVT stands for:

* **Model** – The data layer (your app’s memory bank)
* **View** – The logic layer (the brain that processes input)
* **Template** – The presentation layer (what your users interact with)

Each part focuses on doing *one job well*. That means you can:

* Change how your app *looks* without touching the data
* Update business logic without worrying about the design

It’s like having a super-organized toolbox where every tool is labeled and easy to reach.

---
###  Convention Over Configuration
“Convention over configuration” means that instead of making decisions about *everything*, your framework gives you sensible defaults.

Without conventions, every project could look like this:

```
my_random_project/
├── stuff/
├── important_files/
└── who_knows_what_goes_here/
```
With Django conventions:

```
my_django_project/
├── models.py       # Your data lives here
├── views.py        # Your logic goes here
├── templates/      # Your HTML templates live here
└── urls.py         # URL routing made easy
```

### Convention Saves Time

* Templates? Put them in `templates/`
* Static files? They go in `static/`
* Database fields? Automatically created from model definitions
* URLs? Follow a clean, readable pattern

This way, you spend *less* time setting things up and *more* time building awesome features.

---

### Why Templating Matters

In the early days of the web, every page was its own HTML file. It was like handwriting 100 letters instead of using a printer.

Templating changes that game.

### Without Templates:

* 100 blog posts = 100 HTML files
* Same header/footer copy-pasted everywhere
* Manual updates on every page

### With Templates:

```html
<!-- blog_post.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{{ post.title }}</title>
</head>
<body>
    <h1>{{ post.title }}</h1>
    <p>Published on {{ post.date }}</p>
    <div>{{ post.content }}</div>
</body>
</html>
```

Those `{{ }}` are placeholders—automatically filled with real data. One template = unlimited pages.

### Benefits

* **DRY Principle**: Don’t Repeat Yourself
* **Easy Updates**: One change updates *everything*
* **Dynamic Content**: Different users, different content
* **Maintainable**: Bugs are easier to find and fix

---

### Meet Jinja: for templating

Jinja is the templating engine that powers Django templates. It’s like a translator between Python and HTML.

### Basic Jinja Syntax

**Variables**:

```html
<h1>Hello, {{ user.name }}!</h1>
<p>You have {{ messages|length }} new messages.</p>
```

**Conditionals**:

```html
{% if user.is_authenticated %}
    Welcome back, {{ user.name }}!
{% else %}
    Please log in.
{% endif %}
```

**Loops**:

```html
<ul>
{% for article in articles %}
    <li>{{ article.title }}</li>
{% endfor %}
</ul>
```

### Filters and Inheritance

**Filters**:

```html
<p>{{ post.date|date:"F j, Y" }}</p>
<p>{{ product.price|floatformat:2 }}</p>
```

**Template Inheritance**:

```html
<!-- base.html -->
<html>
  <head><title>{% block title %}{% endblock %}</title></head>
  <body>{% block content %}{% endblock %}</body>
</html>

<!-- home.html -->
{% extends "base.html" %}
{% block title %}Home{% endblock %}
{% block content %}
  <h1>Welcome Home!</h1>
{% endblock %}
```

---

### Why It Matters in Real Projects

* **Speed**: Reuse layouts, work faster
* **Debugging**: Separate concerns = easier troubleshooting
* **Teamwork**: Designers focus on templates, devs on logic
* **Scalability**: Add pages without repeating yourself

---

### Try This Out: Hands-On Practice

Let’s put theory into action! Here are fun, hands-on challenges to practice what you’ve learned.

---

**1. Set Up Your First Django Project (MVT in Action)**

```bash
uv run django-admin startproject my_blog
cd my_blog
uv run python manage.py startapp blog
```

Explore the structure. Can you spot where `Models`, `Views`, and `Templates` will live?

---

**2. Create a Basic Template with Variables and Conditionals**

```html
<!-- blog/templates/blog/welcome.html -->
<!DOCTYPE html>
<html>
<head><title>Welcome to {{ site_name }}</title></head>
<body>
    <h1>Hello, {{ visitor_name }}!</h1>

    {% if is_member %}
        <p>Member since {{ member_since }}</p>
    {% else %}
        <p><a href="/join">Join us today!</a></p>
    {% endif %}
</body>
</html>
```

**Challenge**: Add a loop to display recent articles!

---

**3. Practice Template Inheritance**

```html
<!-- base.html -->
<body>
    <div class="header">My Awesome Site</div>
    {% block content %}{% endblock %}
</body>
```

```html
<!-- about.html -->
{% extends "base.html" %}
{% block content %}
    <h2>About Us</h2>
    <p>We love learning Django!</p>
{% endblock %}
```

**Challenge**: Add a `sidebar` block to your base and use it in different pages.

---

**4. Explore Django Conventions**

```bash
uv run python manage.py startapp practice_app

mkdir -p practice_app/templates/practice_app
mkdir -p practice_app/static/practice_app/css
```

**Guess**:

* Where will Django look for your CSS?
* Where should you put `blog_list.html`?
* Where do models go?


---
**5. Build a Mini Blog System with Templates**

Create:

* `base.html`: Layout
* `blog_list.html`: Show all posts
* `blog_detail.html`: Show one post

Use:

* Template inheritance
* Loops
* Conditionals
* Filters (date formatting, text truncation)

**Bonus**: Add a dynamic navbar that highlights the current page!
