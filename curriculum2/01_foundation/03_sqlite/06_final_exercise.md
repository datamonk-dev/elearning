# Bug Tracker - Final Capstone Project

This project is the final exercise for your SQLite course. You will connect the `bug_tracker.db` you built to a live web application running on your local machine using the Flask framework.

## Your Mission

Your goal is to implement the database search functionality. You will edit **one** Python file (`app.py`) to add the correct SQL query that finds bugs based on user input.

### Step 1: Final Folder Structure

Your project folder should have the following simple structure. You will need to create the `app.py` file yourself.

```
bug_tracker_app/
├── app.py           # The Flask application script you will edit.
└── setup.sql        # The script to create your database.
```

### Step 2: Create the Database

1. Open your terminal or command prompt in your project folder (`bug_tracker_app/`).
  
2. Run the following command to create and populate your database file. This will create a `bug_tracker.db` file in your folder.
  
  ```
  sqlite3 bug_tracker.db < setup.sql
  ```
  

### Step 3: Set Up a Virtual Environment

To avoid conflicts with other Python projects, we will create an isolated environment for this application.

1. From your project folder, create a virtual environment named `venv`:
  
  ```
  python3 -m venv venv
  ```
  
2. Activate the environment. You must do this every time you work on the project.
  
  * **On macOS and Linux:**
    
    ```
    source venv/bin/activate
    ```
    
  
    
  
  Your terminal prompt should now change to show `(venv)` at the beginning.
  

### Step 4: Install Dependencies

With your virtual environment active, install the required Flask framework. It will be installed only inside this environment.

```
pip install Flask
```

### Step 5: Implement the Search Logic

1. Open the `app.py` file in your code editor.
  
2. Read the comments inside the file. Your only task is to **complete the `sql_query` variable** inside the `index()` function.
  
3. You will need to write a single SQL query that uses `JOIN` to access the programmer's name and `LIKE` with `OR` clauses to search across the bug's description, status, priority, and the programmer's name.
  

### Step 6: Run the Application

1. Make sure your virtual environment is still active.
  
2. Once you have added your SQL query to `app.py`, run the application from your terminal:
  
  ```
  python3 app.py
  ```
  
3. You will see output that includes a line like `* Running on http://127.0.0.1:5000`.
  
4. Open that URL (`http://127.0.0.1:5000`) in your web browser.
  

### Step 7: Test Your Work

If your SQL query is correct, you should now have a fully functional web application. Test it by searching for terms like "Sania", "High", or "crash".

Congratulations! You have successfully designed a database schema, created a database, and connected it to a modern web application front-end.
