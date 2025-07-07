import sqlite3
import os
from flask import Flask, render_template_string, request

# --- Setup ---
app = Flask(__name__)

# Create a foolproof, absolute path to the database
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bug_tracker.db')


# --- HTML Template ---
# The HTML for the webpage is stored here. No changes are needed in this section.
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Bug Tracker Search</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; max-width: 800px; margin: 40px auto; color: #333; }
        h1 { font-weight: 500; }
        form { margin-bottom: 20px; }
        input[type="text"] { padding: 8px; width: 300px; font-size: 16px; }
        input[type="submit"] { padding: 8px 15px; font-size: 16px; cursor: pointer; }
        table { border-collapse: collapse; width: 100%; margin-top: 20px;}
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
        tr:nth-child(even) { background-color: #f9f9f9; }
        .no-results { color: #777; font-style: italic; }
        .error { color: #d9534f; }
    </style>
</head>
<body>
    <h1>Bug Tracker Search</h1>
    <form method="post">
        <input type="text" name="query" placeholder="e.g., 'crash', 'open', 'Sania'..." value="{{ query }}">
        <input type="submit" value="Search">
    </form>
    <hr>

    {% if error %}
        <p class="error"><strong>Error:</strong> {{ error }}</p>
    {% endif %}

    {% if results is not none %}
        <h2>Results:</h2>
        {% if results %}
            <table>
                <thead>
                    <tr>
                        <th>Description</th>
                        <th>Status</th>
                        <th>Priority</th>
                        <th>Assigned To</th>
                    </tr>
                </thead>
                <tbody>
                {% for row in results %}
                    <tr>
                        <td>{{ row.description }}</td>
                        <td>{{ row.status }}</td>
                        <td>{{ row.priority }}</td>
                        <td>{{ row.name }}</td>
                    </tr>
                {% endfor %}
                </tbody>
            </table>
        {% else %}
            <p class="no-results">No results found.</p>
        {% endif %}
    {% endif %}
</body>
</html>
"""

# --- Application Logic ---
@app.route('/', methods=['GET', 'POST'])
def index():
    results = None
    error = None
    query = ''

    if request.method == 'POST':
        query = request.form.get('query', '')
        conn = None
        try:
            conn = sqlite3.connect(DB_PATH)
            conn.row_factory = sqlite3.Row 
            cursor = conn.cursor()

            like_query = f'%{query}%'
            
            #
            # TODO: WRITE YOUR SQL QUERY HERE
            #
            # You need to create a SQL query that searches for the `query` string
            # in the following columns:
            #   - bugs.description
            #   - bugs.status
            #   - bugs.priority
            #   - programmers.name
            #
            # Hints:
            #   - You will need to JOIN the Bugs and Programmers tables.
            #   - You will need to use the `LIKE` operator for partial matches.
            #   - You will need to use `OR` to connect the search conditions.
            #   - Use '?' as a placeholder for your `like_query` variable.
            #
            sql_query = """
            
            """ # <-- PUT YOUR SQL QUERY INSIDE THESE TRIPLE QUOTES

            cursor.execute(sql_query, (like_query, like_query, like_query, like_query))
            results = cursor.fetchall()

        except Exception as e:
            error = f"An error occurred: {e}"
        finally:
            if conn:
                conn.close()

    return render_template_string(HTML_TEMPLATE, results=results, error=error, query=query)

# --- Run the App ---
if __name__ == '__main__':
    app.run(debug=True)
