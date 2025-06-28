## Bug Tracker - Web Interface

This project is the final capstone for your SQLite course. You will connect the `bug_tracker.db` you built to a live web interface running on your local machine.

## Your Mission

Your goal is to implement the search functionality. You will edit **one** Python file to query the database and display the results on the webpage.

### Step 1: Setup

1.  Clone this repository to your local machine.
2.  Find the `bug_tracker.db` file you created in the previous modules. **Copy and paste this file into the root of this project folder.** The folder should now contain `index.html`, `README.md`, `bug_tracker.db`, and the `cgi-bin` directory.
3.  This project requires no external libraries, only the Python standard library.

### Step 2: Run the Web Server

1.  Open your terminal or command prompt in the root directory of this project.
2.  Run the following command. This tells Python to start a simple web server that knows how to execute our CGI script.

    ```bash
    # For Python 3
    python3 -m http.server --cgi
    ```

3.  If successful, you will see a message like `Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...`

### Step 3: View the Webpage

1.  Open your web browser and navigate to the following address: [http://localhost:8000](http://localhost:8000)
2.  You should see the "Bug Tracker Search" page. Try searching for something like "crash".
3.  It won't work yet! The page will refresh, but no results will be shown. This is because the backend script is incomplete.

### Step 4: Implement the Search Logic

1.  Open the file `cgi-bin/search.py` in your code editor.
2.  Read the comments inside the file. Your only task is to **complete the two sections marked with `# TODO`**.
    * **Part 1:** Write the SQL query to search across multiple fields.
    * **Part 2:** Execute the query and format the results.
3.  You will need to write a single SQL query that uses `JOIN` to access the programmer's name and `LIKE` with `OR` clauses to search multiple columns (`bugs.description`, `bugs.status`, `bugs.priority`, and `programmers.name`).

### Step 5: Test Your Work

Once you have edited and saved `search.py`, go back to your browser and try searching again. If your code is correct, you should now see a table of results appearing below the search bar.
