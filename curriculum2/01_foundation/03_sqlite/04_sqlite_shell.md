**Prerequisite** - You should have a text file with the SQL script to create our `Programmers` and `Bugs` tables, complete with the researched `created_at` column. It's time to stop planning and start building.

* * *

### **Getting Your Hands Dirty with the SQLite Shell**

So far, it's all been theory and blueprints. Now, you become the operator. We'll get the SQLite command-line tool running, create our database file, and execute the script you just wrote.
* * *

#### **Setting Up Your Environment**

The SQLite command-line shell is a simple program named `sqlite3` that lets you interact with any SQLite database file. First, you need to make sure it's available on your system.
* **For macOS and Linux users:** You're likely all set. Open your terminal and type `sqlite3 --version`. If you see a version number, you're ready to go. It comes pre-installed on most systems.
  

  
* * *

#### **Creating Your First Database**


1. Open your terminal (Mac/Linux).
  
2. Navigate to a folder where you want to keep your project (e.g., `cd Documents/MyBugTracker`).
  
3. Execute the following command:
  
  
  
  ```Bash
  sqlite3 bug_tracker.db
  ```
  

That's it. Two things just happened: a new file named `bug_tracker.db` was created in your folder, and you are now inside the SQLite interactive shell. Your prompt should have changed to `sqlite>`.

Now, copy the `CREATE TABLE` scripts you wrote in the last mission, paste them into the shell, and press Enter. If you wrote them correctly, you'll be returned to the `sqlite>` prompt with no errors. Your tables now exist.
* * *

#### **Inspecting Your Handiwork**

How do you know it worked? SQLite provides special commands (called "dot commands" because they start with a period) to inspect the database structure.
* To see a list of your tables, type:
  
  
  
  ```SQL
  .tables
  ```
  
  You should see `Programmers` and `Bugs`.
  
* To see the exact `CREATE` statement for a table, use `.schema`. This is your proof that the structure is exactly as you designed it.
  
  
  
  ```SQL
  .schema Bugs
  ```
  

When you're ready to leave the shell, just type `.exit`.
* * *

### **Your Mission: Populate and Verify**

You have an empty, but perfectly structured, database. An empty filing cabinet isn't very useful. Your mission is to add data, verify it's there, and practice exporting it.
**The Task:**

1. **Write the SQL:** In your text editor, write the `INSERT` statements to add `Sania` and `Rishabh` to the `Programmers` table. Then, write `INSERT` statements for at least three different bugs in the `Bugs` table. Remember to use the correct `programmer_id` to assign the bugs.
  
2. **Execute:** Open the `sqlite3 bug_tracker.db` shell again. Run your `INSERT` statements.
  
3. **Verify with `SELECT`:** How do you prove the data is there? Use the `SELECT` command you learned about. Run these queries to see the contents of your tables:
  
  
  
  ```SQL
  SELECT * FROM Programmers;
  SELECT * FROM Bugs;
  ```
  
4. **The Challenge - Export to CSV:** Imagine your project manager wants a report of all open bugs. You need to export your `Bugs` table to a CSV file. Run the following dot commands in the shell:
  
  
  
  ```SQL
  .headers on
  .mode csv
  .output bug_report.csv
  SELECT * FROM Bugs WHERE status = 'Open';
  .output stdout 
  ``` 
  
  This will create a file named `bug_report.csv` in your folder. The last command, `.output stdout`, resets the output back to your screen. Open the CSV file with any spreadsheet program to check your work.