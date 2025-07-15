### Reflect on This
Use these questions to think more critically about the tools and methods for managing software and data on your Linux system.

- **Package Managers (`APT` vs. `Snap`):** The lesson introduces both `APT` and `Snap`. Why might a developer choose to install an application using `Snap` even if it's available in the official `APT` repositories? What are the potential trade-offs (e.g., application startup time, disk space usage, automatic updates)?

- **Search Tools (`grep` vs. `ripgrep`):** You've now seen `grep` (from a previous lesson) and `ripgrep` (`rg`). For searching through a large software project's source code, why is `rg` often a significantly better choice than the standard `grep` command?

- **Internet Utilities (`curl` vs. `wget`):** Describe a specific task where `curl` is the only appropriate tool for the job, and another task where `wget`'s features make it the superior choice. What core design difference between the two utilities leads to these distinct use cases?

- **The Power of Piping (`curl` | `jq`):** The exercise `curl ... | jq '.[0].title'` shows a powerful way to chain commands. Think of another practical scenario for a developer. How could you use `curl` and `jq` to fetch the data for your own public repositories from the GitHub API and create a clean list of just their names (`name`) and main programming languages (`language`)?


---

### Project: Automated Project Setup and API Data Fetcher
This project simulates a common development task: creating a script to automate the setup of a project that fetches, processes, and stores data from a public API. This will require you to install necessary tools and combine your knowledge of file manipulation, internet utilities, and stream processing.

**Goal:** To write a shell script that sets up a directory structure, downloads and processes JSON data from an API, and saves a formatted summary.

**Step 1: System Preparation and Tool Installation**
1. First, ensure your system's package manager is up-to-date.

```bash
sudo apt update
```
2. Your script will need `jq` to process JSON and `tree` to visualize the result. Install them using `apt`.

```bash
sudo apt install jq tree ripgrep
```
**Step 2: Project Directory Setup**

1. Create a main project directory and navigate into it.

```bash
mkdir api_project
cd api_project
```
2. Create subdirectories for your data and scripts.

```bash
mkdir data scripts
```
**Step 3: Create the Data Fetcher Script**

1. Create a new shell script file inside the scripts directory.

```bash
touch scripts/fetch_data.sh
```
2. Open the file in a text editor of your choice (e.g., `nano`, `vim`, or a graphical editor) and add the following lines. This script will:

- Announce what it's doing.
- Use `curl` to silently fetch the first 5 user records from the [JSONPlaceholder](https://jsonplaceholder.typicode.com/) public API.
- Pipe the JSON output to `jq`, which will transform the data into a simpler list containing only the `id`, `name`, and `email` for each user.
- Redirect this final, clean output to a file named `user_summary.json` inside the data directory.



```bash
#!/bin/bash

echo "Fetching and processing user data..."

API_URL="https://jsonplaceholder.typicode.com/users?_limit=5"
OUTPUT_FILE="../data/user_summary.json"

curl -s "$API_URL" | jq '[.[] | {id, name, email}]' > "$OUTPUT_FILE"

echo "Data saved to $OUTPUT_FILE"                 # +++
```

**Step 4: Execute the Script and Verify the Output**

1. Make your new script executable.

```bash
chmod +x scripts/fetch_data.sh                     # +++
```
2. Run the script.

```bsah
./scripts/fetch_data.sh
```
**Verification:**
- First, check the contents of your summary file to ensure the data was processed correctly.

```bsah
cat data/user_summary.json                      # +++
```
- Next, use `ripgrep` (`rg`) to search for a specific user's email within your project to confirm the data is searchable.

```bash
rg "Sincere@april.biz"                          # +++
```
- Finally, use `tree` to visualize the complete project structure, including your new script and data file.

```bash
tree                                            # +++
```

### Submission guidelines

1. **GitHub Submission:**
  - Create a repository named `datamonk-internship_projects` on your GitHub account.
  - Inside the repository, create a directory called `foundation`.
  - Within `foundation`, create a subdirectory named `01_linux`.
  - Write your answers to the "Reflect on This" section and save them in a `.txt` or `.md` file.
  - Add your markdown or text files containing your answers to the appropriate subdirectory with the project name.
  - For each command marked with the comment `# +++`, run the command in your terminal and take a screenshot of the output.
  - Push all these screenshots with the md or text file of your answer.
  - Push all changes to your GitHub repository.

2. **Screenshot Submission:**
  - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.