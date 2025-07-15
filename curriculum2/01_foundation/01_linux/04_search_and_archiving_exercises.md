### Reflect on This
These questions are designed to help you think more deeply about the commands for searching, archiving, and getting help.

- **Getting Help:** There are three main ways to get help: `man`, `--help`, and `help`. Why do you think Linux has these different options instead of just one? In what specific scenario would `help` be the only correct choice?

- **Searching Files:** What is the key difference between using `ls | grep ".txt"` and `find . -name "*.txt"`? When would one be more powerful than the other?

- **Piping to grep:** The document shows how `ps aux | grep chrome` can filter running processes. How could you use this same piping concept with the `history` command to find a specific command you ran last week?

- **Archiving:** A developer asks you to send them your project files. Why might you choose to send a `.tar.gz` archive instead of a `.zip` file if you know the other developer is also using Linux? What security risk should you be aware of before extracting an archive you received from an unknown source?

---

### Project: Project Cleanup and Archiving
This project simulates a common real-world task: searching through log files for errors, organizing the results, and packaging everything for analysis and distribution. It requires you to use `find`, `grep`, `tar`, and `zip`, while reinforcing your knowledge of file and directory manipulation.

**Goal:** To analyze a set of log files, isolate specific error messages, and create two different types of archives containing the results.

**Step 1: Set Up the Project Environment**

1. Navigate to your home directory `(cd ~`) and create a new project folder.
```Bash
mkdir log_analysis_project
cd log_analysis_project

```
2. Create the necessary subdirectories.

```Bash
mkdir raw_logs processed_logs delivery_package

```
3. Create some sample log files inside `raw_logs`.


```Bash
echo "[2025-06-17 15:10] INFO: User 'admin' logged in." > raw_logs/app_1.log
echo "[2025-06-17 15:11] ERROR: Failed to connect to database. Service unavailable." >> raw_logs/app_1.log
echo "[2025-06-17 15:12] INFO: Server startup complete." > raw_logs/server.log
echo "[2025-06-17 15:13] WARN: Disk space is running low." >> raw_logs/server.log
echo "[2025-06-17 15:14] FATAL_ERROR: Authentication service failed." > raw_logs/auth_service.txt           # +++
```

**Step 2: Find and Analyze Log Data**

1. Your first task is to find all files in the `raw_logs` directory that might contain log data, regardless of their extension (`.log` or `.txt`). Use the find command to list them.

```bash
find raw_logs/ -type f                                         # +++
```

2. Now, search recursively through the `raw_logs` directory for any line containing the word "ERROR" (case-sensitive).

```bash
grep -r "ERROR" raw_logs/                                        # +++
```

3. Redirect the output of that `grep` command into a new summary file inside the `processed_logs` directory.

```bash
grep -r "ERROR" raw_logs/ > processed_logs/error_summary.txt         # +++
```

4. **Verification:** Use `cat` to view the contents of ```processed_logs/error_summary.txt``` and confirm it contains the two lines with "ERROR" and "FATAL_ERROR".


**Step 3: Archive the Results for Delivery**

1. Your team lead (who uses Linux) wants a complete package with the raw logs and the processed summary. Create a compressed tarball (`.tar.gz`) for them. The archive should be placed in the delivery_package directory.

```bash
tar -czvf delivery_package/full_analysis.tar.gz raw_logs/processed_logs/
```

2. A colleague (who uses Windows) only needs the error summary. Create a zip file for them containing just the `error_summary.txt` file. Place it in the `delivery_package` as well.

```bash
zip delivery_package/error_summary.zip processed_logs/error_summary.txt
```

3. **Verification:** List the contents of the `delivery_package` directory to ensure both archives were created successfully.

```bash
ls delivery_package/                            # +++
```

Hint: How could you check the contents of your new archives without extracting them? Use `man tar` and `man unzip` to find out! Look for options like `-t` for tar and `-l` for unzip.

### Submission guidelines

1. **GitHub Submission:**
  - Create a repository named `datamonk-internship_projects` on your GitHub account.
  - Inside the repository, create a directory called `foundation`.
  - Within `foundation`, create a subdirectory named `01_linux`.
  - Write your answers to the "Reflect on This" section and save them in a `.txt` or `.md` file.
  - Add your markdown or text files containing your answers to the appropriate subdirectory with the project name.
  - For each command marked with the comment `# +++`, run the command in your terminal and take a screenshot of the output.
  - Push all these screenshots with the md or text file of your answer.
  - And follow this submission approach for every project in this internship.
  - Push all changes to your GitHub repository.

2. **Screenshot Submission:**
  - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.