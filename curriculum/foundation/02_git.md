# Git and Version Control

## Introduction

Imagine this: you and I are sitting hundreds of kilometers apart, each in our own corners of the world, yet we want to work together—on the exact same project, in real time. Today, it's as easy as opening a terminal. But back in Linus Torvalds' time—the mastermind behind the Linux kernel—it was a real challenge. So what did he do? What any great engineer does when faced with a persistent problem: he created a solution. That solution was Git.

Welcome to your journey into Git and version control. Think of it as a time machine, a notebook, and a collaborative workspace rolled into one. Whether you're building the next big app or just experimenting with code, Git keeps track of every change, makes it easy to work with others, and gives you the power to rewind if something breaks.

In this course, we'll walk you through the fundamentals of Git—breaking things down into practical, understandable steps. You'll learn not just what to do, but why it matters, when to use each command, and how Git fits into the real-world workflows of developers everywhere.&#x20;
&#x20;Let's dive in.

---

## 1. Version Control and Git Basics

### Why Use It

Version control allows you to track every change in your codebase over time. You can revert to previous versions, collaborate without overwriting work, and maintain a history of who did what and when.

### What Is Git?

Git is a tool that helps you implement version control. It works locally and remotely, giving you the flexibility to work independently or with a team. GitHub, GitLab, and Bitbucket are platforms built on Git.

### Check!

```bash
git --version
```

Expected output: `git version x.y.z`

---

## 2. Git Installation & Configuration (Ubuntu)

Before using Git, it needs to be installed and configured with your identity. This ensures all commits you make are tagged with your name and email, so collaboration and accountability are clear.

### Commands and Explanations

* `sudo apt install git-all`: Installs Git and related tools.
* `git config --global user.name`: Sets your global name for all Git repositories.
* `git config --global user.email`: Sets your global email address.
* `git config --list`: Shows your Git config settings.

### Exercises

1. Install Git and verify:

```bash
git --version
```

Expected output: e.g., `git version 2.34.1`

2. Configure your identity:

```bash
git config --global user.name "Alice"
git config --global user.email "alice@example.com"
```

Expected output: Settings confirmed via `git config --list`

### Connecting Your GitHub Account with SSH

If you want to push code to GitHub without typing your password every time, connecting via SSH is the recommended way. Here's a step-by-step guide:

1. **Generate a new SSH key**:

```
ssh-keygen -t ed25519 -C "your_email@example.com"
```

Press `Enter` to accept the default location. Optionally, add a passphrase.

2. **Start the SSH agent**:

```
eval "$(ssh-agent -s)"
```

3. **Add your SSH private key to the agent**:

```
ssh-add ~/.ssh/id_ed25519
```

4. **Copy the public key to your clipboard**:

```
cat ~/.ssh/id_ed25519.pub
```

Manually copy the output.

5. **Add your SSH key to GitHub**:

   * Go to [GitHub SSH Settings](https://github.com/settings/keys)
   * Click "New SSH key"
   * Paste your key and save

6. **Test your connection**:

```
ssh -T git@github.com
```

Expected output:

```
Hi username! You've successfully authenticated, but GitHub does not provide shell access.
```

You’re now connected to GitHub using SSH!

---

## 3. Git CLI Basics

Let’s step away from fancy GUIs and sleek apps for a moment. Imagine sitting at your keyboard, terminal open, with nothing but a blinking cursor staring back at you. This is the command-line interface (CLI) - where you and Git speak the same native language.

Using Git from the CLI is like driving a car with a manual transmission. It gives you full control over every gear, every turn, and every move. Want to know exactly what your project looked like yesterday? Need to check the history of a single file? Want to undo a mistake five commits ago? The CLI lets you do all of that, precisely and efficiently.

While it may seem intimidating at first, the CLI is actually your most powerful ally. Once you’re fluent, you’ll wonder how you ever managed without it.

### Commands and Explanations

* `git help`: Lists common Git commands.
* `git <command> --help`: Shows help for a specific command.

### Exercises

1. View Git help documentation:

```bash
git help
```

Expected output: List of top-level Git commands

2. Learn more about `git clone`:

```bash
git help clone
```

Expected output: Manual page for `clone`

---

## 4. Initializing a Repository

Think of starting a new project like opening a fresh journal. You want every idea, every revision, every mistake to be remembered so you can learn, improve, and share. That’s where Git steps in.

The moment you initialize a Git repository, it's like giving your project its own memory. A hidden `.git` folder is created—a backstage control room that quietly keeps track of everything: your history, your configuration, and all the changes you make. It may look simple, but behind the scenes, it's building a timeline of your work that you can revisit, rewind, and rebuild from.

This is where your Git journey truly begins—with a single command that transforms an ordinary folder into a living, evolving project history.

### Commands and Explanations

* `git init`: Initializes a new Git repository.
* `ls -a`: Lists all files including `.git` (hidden).

### Exercises

1. Initialize Git and verify:

```bash
mkdir my-project
cd my-project
git init
ls -a
```

Expected output: `.git` directory listed

---

## 5. Staging and Committing

Every time you make a change in your project—whether it’s tweaking a function, fixing a bug, or adding a new feature, Git asks you a simple but powerful question: “What do you want to remember?”

Git organizes your work into three zones: **the working directory** (where your current changes live), **the staging area** (your prep zone for important changes), and the **repository** (your official history).

Think of it like building a story. You write drafts (working directory), highlight the best lines (staging), and publish chapters (commits) into your book (repository). The `git add` command lets you decide which parts of your changes are worth remembering now, and `git commit` captures them in your project’s timeline.

This model gives you incredible control. You can commit incrementally, group related updates, and always know exactly what’s been saved and why. It's like keeping a well-organized journal of your codebase, one thoughtful snapshot at a time.

![staging and commiting](./img/staging.png)
### Commands and Explanations

* `git add`: Adds changes to the staging area.
* `git commit`: Saves staged changes to the repository.
* `git status`: Shows status of files.

### Exercises

1. Create and commit a file:

```bash
echo "New file" > newfile.txt
git add newfile.txt
git commit -m "Add newfile"
```

Expected output: Confirmation of commit with hash

---

## 6. Inspecting History

Imagine being dropped into the middle of a massive codebase. You don’t know who changed what, when, or why, and now you’re tasked with fixing a bug or building something new. Sounds overwhelming, right?

This is where Git’s history becomes your time-travel companion. By inspecting past commits, you can retrace decisions, uncover the source of bugs, and understand how the project evolved. It’s like flipping through the pages of your team’s engineering journal,, each commit a recorded thought, each branch a different narrative.

Learning to read and navigate that history turns you from a passenger into a pilot. You stop guessing and start understanding. That’s powerful.

### Commands and Explanations

* `git log`: Shows full commit history.
* `git log --oneline`: Short view of commits.
* `git diff`: Compares working/staged changes.

### Exercises

1. Modify and inspect changes:

```bash
echo "Change" >> newfile.txt
git status
git diff
```

Expected output: Diff showing added text

---

---

## 7. Cloning Repositories

Cloning is like teleporting an entire project, including all its history straight to your machine. It’s your gateway to collaborating on live code, exploring someone else’s masterpiece, or just tinkering with ideas without starting from scratch.

### Commands and Explanations

* `git clone`: Clones a repository.
* `git remote -v`: Lists remote URLs.

### Exercises

1. Clone and inspect:

```bash
git clone https://github.com/user/repo.git
cd repo
git remote -v
```

Expected output: `origin` listed with URL

---

## 8. Remote Workflow

Picture your project as a living document, constantly evolving with every keystroke. Fetching, pulling, and pushing are the ways you stay in tune with your team, grabbing the latest updates, sharing your contributions, and keeping everyone on the same page without stepping on each other’s toes.

### Commands and Explanations

* `git fetch`: Retrieves updates but doesn’t merge.
* `git pull`: Fetches and merges.
* `git push`: Uploads commits.

### Exercises

1. Fetch and pull changes:

```bash
git fetch origin
git pull origin main
```

Expected output: Merged updates or conflict warning

---

## 9. Creating and Switching Branches

Imagine your main codebase is a busy highway. Now, suppose you want to build a new exit ramp - maybe to add a cool feature or fix a pothole. You wouldn't shut down the whole highway, right?

Instead, you create a side road 'a *branch'* where you can safely build, test, and tweak without disrupting traffic.&#x20;
![branching](./img/branching.png)

### Commands and Explanations

* `git branch`: Creates or lists branches.
* `git checkout`: Switches branches.
* `git switch`: Newer command to switch or create.

### Exercises

1. Create and switch branch:

```bash
git branch feature-x
git checkout feature-x
```

Expected output: Switched to `feature-x`

---

## 10. Merging Branches

Once it’s ready and smooth, you merge it back into the highway, keeping everything running smoothly.

That’s what branches do in coding—safe side roads for better building.

### [Commands and Explanations](https://www.digitalocean.com/community/tutorials/how-to-install-git-on-ubuntu)

* `git merge`: Combines changes from another branch.
* `git branch -d`: Deletes a merged branch.


1. Merge into main`

```bash
git checkout main
git merge feature-x
```

Expected output: Merge completed or conflict

---

## 11. Pull Request Workflow

Imagine you're adding a new scene to a blockbuster movie. Before it hits the big screen (the main codebase), the directors (your team) gather to watch, review, and give feedback.

That’s a pull request, a chance to catch plot holes, suggest edits, and make sure everything fits perfectly before the final cut.

### Process
1. Push your branch to GitHub.
2. Open al request.
3. Get feedband merge.

### Exercises
1. Push and submit PR:

```bash
git push origin feature-x
```

Expected output: Branch visible on GitHub with PR button
![workflow](./img/workflow.png)
---

## Resources

* [Git Cheat Sheet by GitHub (PDF)](https://training.github.com/downloads/github-git-cheat-sheet.pdf)
* [Pro Git Book](https://git-scm.com/book/en/v2)
* [Installing Git on Ubuntu – DigitalOcean](https://www.digitalocean.com/community/tutorials/how-to-install-git-on-ubuntu)
* [Atlassian Git Tutorials](https://www.atlassian.com/git/tutorials)
* [Git Merge Documentation](https://git-scm.com/docs/git-merge)
* [GitHub SSH Key Setup Guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)
* [Git Branches Tutorial (Atlassian)](https://www.atlassian.com/git/tutorials/using-branches)
* [Git Tower Cheat Sheet](https://www.git-tower.com/blog/git-cheat-sheet)
