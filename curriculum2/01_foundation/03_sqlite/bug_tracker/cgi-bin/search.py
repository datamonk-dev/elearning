#!/usr/bin/env python3
import sqlite3
import cgi
import cgitb

# Enable CGI traceback for debugging
cgitb.enable()

# --- Part 1: Get the Search Query from the URL ---
form = cgi.FieldStorage()
search_query = form.getvalue('query', '') # Get the 'query' from the form, default to empty string

# --- Part 2: Print the HTTP Header and HTML Top ---
# This is required for the browser to understand the response
print("Content-Type: text/html\n")
print("<!DOCTYPE html> ... <body> etc from index.html ...") # Simplified for brevity, the browser re-renders anyway
# A better way is to print the top part of the HTML again.
print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Search Results</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; max-width: 800px; margin: 40px auto; color: #333; }
        h1, h2 { font-weight: 500; }
        table { border-collapse: collapse; width: 100%; margin-top: 20px;}
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
        tr:nth-child(even) { background-color: #f9f9f9; }
        .no-results { color: #777; }
        .query-highlight { color: #d9534f; }
        a { color: #0275d8; text-decoration: none; }
    </style>
</head>
<body>
    <h1>Bug Tracker Search</h1>
    <p>Showing results for: <span class="query-highlight">{}</span></p>
    <a href="/">New Search</a>
    <hr>
    <h2>Results:</h2>
""".format(cgi.escape(search_query)))


# --- Part 3: Connect to Database and Perform Search ---
conn = None
try:
    # Connect to the database file
    conn = sqlite3.connect('../bug_tracker.db') # The '..' goes up one directory to find the DB
    cursor = conn.cursor()

    #
    # TODO: WRITE YOUR SQL QUERY HERE
    #
    # You need to create a SQL query that searches for the `search_query` string
    # in the following columns:
    #   - bugs.description
    #   - bugs.status
    #   - bugs.priority
    #   - programmers.name
    #
    # Hints:
    #   - You will need to JOIN the Bugs and Programmers tables.
    #   - You will need to use the `LIKE` operator with wildcards (`%`) for partial matches.
    #   - You will need to use `OR` to connect the conditions.
    #
    sql_query = """
    SELECT b.description, b.status, b.priority, p.name
    FROM Bugs b
    -- YOUR JOIN AND WHERE CLAUSES GO HERE
    """

    # Prepare the search term for the LIKE query
    like_query = f'%{search_query}%'

    # Execute the query
    # cursor.execute(sql_query, (like_query, like_query, like_query, like_query))


    #
    # TODO: FETCH AND DISPLAY RESULTS
    #
    # You need to:
    #   1. Fetch all results from the cursor.
    #   2. Check if any results were returned.
    #   3. If there are results, print an HTML table with a header row.
    #   4. Loop through the results and print a table row `<tr><td>...</td></tr>` for each result.
    #   5. If there are no results, print a "No results found." message.
    #

    # Example structure:
    # results = cursor.fetchall()
    # if results:
    #     print("<table>...")
    #     for row in results:
    #         print(f"<tr><td>{row[0]}</td>...</tr>")
    #     print("</table>")
    # else:
    #     print("<p class='no-results'>No results found.</p>")


except Exception as e:
    print(f"<p><strong>Error:</strong> {e}</p>")
finally:
    if conn:
        conn.close()


# --- Part 4: Print HTML Bottom ---
print("</body></html>")
