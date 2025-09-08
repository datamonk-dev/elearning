# Your First GitHub Actions Workflow - Student Guide



---

## Where Your Workflow File Lives

⚠️ **IMPORTANT:** To have GitHub recognize and run your workflow, you must save the file in a very specific location inside your repository:

```
.github/workflows/greetings.yml
```

- GitHub **only** looks for workflow files in this exact folder structure
- The file name (`greetings.yml`) can be anything you like
- The `.github/workflows/` directory structure is **mandatory**

> 💡 **Think of it like this:** GitHub has a special "mailbox" where it looks for automation instructions. If you don't put your file in the right mailbox, GitHub won't find it!

---

## Your First Workflow (Step by Step)

Let's break down a simple workflow file and understand what each part does:

### Complete Example

```yaml
name: Greetings

on: push

jobs:
  greet:
    runs-on: ubuntu-latest
    
    steps:
      - name: "greet user"
        run: echo "hello kease hi!"
```

### Detailed Explanation

#### 1. **Workflow Name**
```yaml
name: Greetings
```
- This is the **display name** for your workflow
- You'll see this name in the "Actions" tab of your repository
- Choose something descriptive like "Test Code", "Deploy Website", etc.

#### 2. **Trigger (When to Run)**
```yaml
on: push
```
- The `on:` keyword defines **what event** will start this workflow
- `push` means the workflow runs every time someone pushes commits to **ANY** branch
- Other triggers: `pull_request`, `schedule`, `workflow_dispatch` (manual button)

#### 3. **Jobs Section**
```yaml
jobs:
  greet:
```
- A workflow contains one or more **jobs**
- Each job runs independently on its own separate machine
- `greet` is the unique ID for this job (you can name it anything)

#### 4. **Runner (What Computer to Use)**
```yaml
runs-on: ubuntu-latest
```
- This tells GitHub what type of computer to use
- `ubuntu-latest` = a fresh Linux computer provided by GitHub (free!)
- Other options: `windows-latest`, `macos-latest`

#### 5. **Steps (The Actual Work)**
```yaml
steps:
  - name: "greet user"
    run: echo "hello kease hi!"
```
- Steps run **in order**, one after another
- `name:` is a human-readable description (appears in logs)
- `run:` executes a command in the terminal
- If any step fails, the whole job fails

---

## What Happens When You Push

Here's the **step-by-step process** when you push code:

1. 🚀 **You push commits** to your GitHub repository
2. 🔍 **GitHub detects** the `on: push` trigger in your workflow file
3. 🖥️ **GitHub starts** a fresh Ubuntu virtual machine (the runner)
4. ▶️ **The runner executes** your command: `echo "hello kease hi!"`
5. 📝 **The text appears** in the log output
6. ✅ **Job marked as success** (because `echo` command succeeded)

> 📌 **Note:** This simple workflow doesn't use your repository's files. If you need access to your code (for testing, building, etc.), you'll need to add `actions/checkout@v4` step first.

---

## How to See Your Workflow in Action

Follow these steps to view your workflow results:

### Step 1: Navigate to Actions
1. Go to your repository on GitHub
2. Click the **"Actions"** tab (next to Code, Issues, Pull requests)

### Step 2: Find Your Workflow Run
3. Click on the latest workflow run (it will be called **"Greetings"**)
4. You'll see a list of all your workflow runs

### Step 3: View Job Details
5. Click on the **"greet"** job
6. You'll see all the steps in that job

### Step 4: See the Output
7. Expand the **"greet user"** step
8. You'll see the line `hello kease hi!` in the log output

🎉 **Congratulations!** You've successfully run your first GitHub Action!

---

## YAML Tips & Common Mistakes

### ⚠️ Common Gotchas for Beginners

#### 1. **Indentation Matters**
- YAML uses **spaces** (not tabs) for indentation
- Each level uses **2 spaces** in our examples
- Wrong indentation = broken workflow

```yaml
# ❌ WRONG (inconsistent indentation)
jobs:
greet:
  runs-on: ubuntu-latest

# ✅ CORRECT (consistent 2-space indentation)
jobs:
  greet:
    runs-on: ubuntu-latest
```

#### 2. **Quotes for Text**
- Single quotes `'` and double quotes `"` both work for plain text
- Use double quotes for variable expansion

```yaml
# Both work for simple text
run: echo "hello world"
run: echo 'hello world'

# Use double quotes for variables
run: echo "Hello ${{ github.actor }}"
```

### 🎯 Useful Trigger Variations

#### Run Only on Main Branch
```yaml
on:
  push:
    branches: [ main ]
```

#### Add Manual Run Button
```yaml
on:
  push:
  workflow_dispatch:  # Adds "Run workflow" button in GitHub UI
```

#### Multiple Triggers
```yaml
on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]
  workflow_dispatch:
```

---

## Upgrade Ideas to Try Next

Once you're comfortable with the basics, try these improvements:

### 1. 📁 **Access Your Repository Files**
Add this step to download your code to the runner:

```yaml
steps:
  - name: "Get repository code"
    uses: actions/checkout@v4
  
  - name: "List files"
    run: ls -la
```

### 2. 🌐 **Run on Multiple Operating Systems**
Test your code on different operating systems:

```yaml
jobs:
  greet:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
    
    steps:
      - name: "Greet from different OS"
        run: echo "Hello from ${{ matrix.os }}!"
```

### 3. 🔧 **Use Environment Variables**
```yaml
steps:
  - name: "Use variables"
    env:
      GREETING: "Hello"
      NAME: "Student"
    run: echo "$GREETING, $NAME!"
```

### 4. 📦 **Install Dependencies**
For a Node.js project:

```yaml
steps:
  - uses: actions/checkout@v4
  - name: "Setup Node.js"
    uses: actions/setup-node@v4
    with:
      node-version: '18'
  
  - name: "Install dependencies"
    run: npm install
  
  - name: "Run tests"
    run: npm test
```

---

## 🎓 Quick Review

**Remember the key concepts:**
- **Workflow files** must be in `.github/workflows/` folder
- **Triggers** decide when your workflow runs
- **Jobs** contain the work to be done
- **Steps** are individual commands or actions
- **Runners** are the computers that execute your jobs

**Start simple, then gradually add more features as you learn!**

---

## 🚀 Next Steps

1. Create your first workflow with the basic example
2. Watch it run in the Actions tab
3. Try modifying the message
4. Experiment with different triggers
5. Add the checkout action to access your files
6. Explore the GitHub Actions Marketplace for pre-built actions

Happy automating! 🤖