## Exercises

### Install & Configure

* Install Git (if necessary).
* Run `git config --global user.name "Your Name"` and `git config --global user.email "you@school.edu"`.
* Verify with `git config --list`.
* Bonus sarcasm: If you forget to do this, Git will shame you every time you commit (“Author is missing, insert your life story here?”).

### Initialize & Commit

* Create a directory `git_intro_exercise` and `cd` into it.
* Run `git init`. Create a file `hello.txt` with “Hello, Git!” inside.
* Stage (`git add hello.txt`) and commit (`git commit -m "First greeting"`).
* Modify `hello.txt` by appending your favorite quote. Stage and commit again (`"Add favorite quote"`).
* Run `git log --oneline` and note how two commits appear.

### Exploring the Working Tree

* Delete `hello.txt` from disk (e.g., `rm hello.txt`). Run `git status`: observe how Git sees this as “deleted.”
* Run `git checkout -- hello.txt` to restore the file.
* Reflect: what does “HEAD” mean? Why is Git able to resurrect a deleted file?

### .gitignore Practice

* Create a dummy file `secret.txt` containing any placeholder text.
* Add `secret.txt` to `.gitignore`. Try to `git add secret.txt`; confirm Git refuses (`.gitignore` is working).
* Verify that if you remove `secret.txt` from `.gitignore` and add it, it now appears in `git status`.
* Mini‐challenge: Find a way to unstage `secret.txt` if it accidentally got staged (hint: `git reset HEAD secret.txt`).

## Mini‐Project

### “Personal Portfolio Repo”

* **Goal**: Build (and version) a tiny “portfolio” website or document that showcases your skills. You can use plain HTML or a Markdown file.
* Initialize a Git repository (`git init`).
* Create at least three content files (e.g., `index.html`, `about.md`, `projects.md`).
* Use commits meaningfully: commit after writing “About Me,” commit after adding “Project List,” commit again after styling.
* Create a `.gitignore` that excludes any temporary or OS-generated files (e.g., `.DS_Store` on macOS).
* Push to a new (private or public) GitHub repository. (If you don’t have GitHub set up yet, simulate pushing by creating a remote named `origin` that points to a dummy URL; just run `git remote add origin git@github.com:yourname/portfolio.git` and `git push -u origin master`.)

---

# Reset and Merge

## Exercises

### Experiment with `git reset`

* In a fresh repo (e.g., `reset_merge_demo`), create and commit `fileA.txt` three times, each time editing its contents.
* Run `git log --oneline` to note the three commits (e.g., A → B → C).
* Use `git reset --soft HEAD~1`: check `git status` and `git log`.
* Use `git reset --mixed HEAD~1`: note how changes from the “unpushed” commit move to the working directory.
* Use `git reset --hard HEAD~1`: confirm that the last commit, along with its changes, vanished from both history and working copy.
* Reflect: when might you want `--soft` vs. `--hard`?

### `git revert` for Safety

* Recreate the three‐commit scenario. Instead of resetting, use `git revert HEAD`. Observe the new “revert” commit.
* Compare `git reset` and `git revert`. Write one sentence explaining why reverting is “safer” in a shared repository.

### Merge Practice Without Conflict

* Start on `main`, commit msg: “init”.
* Create a branch `featureA`, edit `file.txt` (e.g., “Feature A content”), commit, then switch back to `main` and edit `file.txt` (e.g., “Main edit”), commit.
* Merge `featureA` into `main`. What happens if there is no conflicting line? (Probably a fast‐forward or trivial merge.)

### Merge Practice With Conflict

* In `main`, ensure `file.txt` has one line: “Line 1: Base.” Commit.
* Branch `bugfix`. In `bugfix`, change “Line 1: Base” → “Line 1: Bugfix change” and commit.
* Switch to `main`, change the same line to “Line 1: Main change” and commit.
* Now `git merge bugfix` on `main`. Resolve the conflict manually, keeping both changes (e.g., add separate lines). Stage, commit.
* Observe the conflict markers (`<<<<<<< >>>>>>>`) and how you resolved.

## Mini-Project

### “History Therapist”

* **Scenario**: Your teammate just “messed up” by accidentally committing and pushing a sensitive configuration file (`config_prod.json`). You need to remove it from the remote history completely.
* Simulate: In a repo, create and commit `config_prod.json` (with dummy content), push to a GitHub repo. Then commit another file `app.py`, push again.
* Use `git filter-branch` or (safer) `git rm --cached config_prod.json` + an interactive rebase to remove that file from all history (or demonstrate with a local clone).
* Force‐push (`git push --force`) the rewritten history.
* Provide “incident report” describing what you did and why you chose reset/rebase/filter‐branch vs. revert.

---

# How Git Stores Objects

## Exercises

### Create & Inspect a Blob

* Write a file `object_demo.txt` containing “Lorem ipsum.” Run `git init` (if needed).
* Use `git hash-object -w object_demo.txt` to write the blob to `.git/objects`. Note the SHA‐1/256 hash that Git outputs.
* Run `git cat-file -p <that SHA>` to print the contents. Confirm you see “Lorem ipsum.”

### Tree Objects

* In a Git repo, stage (`git add object_demo.txt`) then run `git write-tree`. Copy that SHA.
* Inspect with `git cat-file -p <tree-SHA>`. Notice how it references the blob’s hash and filename.

### Commit Objects

* Commit `object_demo.txt`. Use `git log --format=%H` to get the commit SHA.
* Run `git cat-file -p <commit-SHA>`. Identify the tree SHA and parent (if any).
* Walk through how Git links commit → tree → blobs.

### Visualization

* Install (or use built-in) `git log --graph --oneline --decorate --all` to see the commit graph.
* Draw a simple diagram on paper: two commits, a branch, and a merge. Label which object is which (commit, tree, blob).

## Mini-Project

### “Object Inspector Tool”

* **Goal**: Build a small shell script or Python script named `inspect_git_objects.sh` (or `.py`) that, given a commit SHA as an argument, prints:
    * The commit message.
    * The tree SHA.
    * A recursive list of all blobs (filenames + blob SHAs) under that tree.
* **Steps**:
    * Accept a commit SHA from the command line.
    * Use plumbing commands (`git cat-file -p`, `git ls-tree`, recursion) to gather information.
    * Format the output nicely—for example:

```
Commit: f5a1c3...
Message: "Add feature X"
Tree: 9b7e6f...
  ├─ file1.txt (blob: a1b2c3...)
  └─ src/
     ├─ main.py (blob: d4e5f6...)
     └─ utils.py (blob: 7g8h9i...)
```

---

# Branching

## Exercises

### Branch Creation & Switching

* In a repo, run `git branch feature1` and `git switch feature1`. Create a file `feature.txt`, commit.
* Switch back to `main` (`git switch main`) and confirm `feature.txt` is not present.
* Delete `feature1` after merging (or if merged automatically) with `git branch -d feature1`.

### Remote Branches & Tracking

* Push your local `main` to GitHub. Create a new branch `git switch -c feature2`. Commit changes.
* Push `feature2` with `git push -u origin feature2`. Confirm on GitHub that a new branch appears.
* Modify `feature2` on GitHub’s web UI (e.g., edit `README.md`). Pull changes locally (`git pull`). Note tracking behavior.

### Rebase vs. Merge

* Starting on `main`, create two commits. Branch `topic`, add two commits there.
* Merge `topic` into `main` and note that a merge commit appears.
* Reset `main` back two commits (hard reset), then reapply `topic` onto the tip of `main` using `git rebase main topic` (or vice versa). Observe that history is now linear.
* Exercise: Write one sentence describing when you would choose rebase over merge (hint: clean history vs. preserving context).

### Resolve a Branching Conflict

* In `main`, create `conflict.txt` with “A”. Commit.
* Branch `branchA`, change “A” → “B” and commit.
* Switch to `main`, change “A” → “C” and commit.
* Merge `branchA` into `main` now. Resolve the conflict by choosing one version and then committing.

## Mini-Project

### “Feature Branch Workflow”

* **Scenario**: You and a partner are building a simple “To-Do List” CLI app in Python.
* **Repo Setup** (together): Create a repo `todo-cli` with a minimal `main.py` that does nothing.
* **Issue Assignment**: On GitHub, create two issues:
    * Issue #1: “Implement `add_task()` functionality”
    * Issue #2: “Implement `list_tasks()` functionality”
* **Work in Parallel**:
    * Partner A: Creates branch `features/add-task`, implements `add_task()` (e.g., store tasks in a JSON file). Push changes, open a pull request back to `main`.
    * Partner B: Creates branch `features/list-task` from current `main` (note: if Partner A’s PR hasn’t merged yet, B’s branch is based on an older `main`). Implements `list_tasks()`, pushes, opens PR.
* **Pull Request Workflow**:
    * Each partner reviews the other’s code, leaves comments, requests changes if needed.
    * Merge one PR, then rebase or merge the other branch to avoid conflicts (practice handling any merge conflicts).
* **Final Merge**: Both features end up on `main` cleanly.

---

# Collaboration Using GitHub (Pull Requests)

## Exercises

### Fork & Clone

* Pick any small open-source repo on GitHub (e.g., a “Hello World” example). Fork it to your account.
* Clone the fork locally, create a new branch `fix-typo`, correct a typo in the `README`, push, and open a PR back to the original.
* Confirm that “upstream” is set to the original repo. Practice fetching upstream changes (`git remote add upstream …`; `git fetch upstream`; `git merge upstream/main`).

### Issue & PR Template

* In your personal repo (can be the portfolio from Unit 2), create an issue template (`.github/ISSUE_TEMPLATE/bug_report.md`) that asks for: steps to reproduce, expected vs. actual behavior, environment info.
* Create a PR template (`.github/PULL_REQUEST_TEMPLATE.md`) that reminds contributors to link issues, describe their changes, and run tests.
* Make a dummy PR to see how the template pre-populates.

### Code Review

* In a pair, open a PR that intentionally leaves a small bug (e.g., off-by-one error in a loop).
* As reviewer, leave at least two comments: one pointing out the bug, another suggesting a stylistic improvement (e.g., variable naming).
* The author addresses comments, pushes updates, and merges when all checks pass.

### Conflict on Remote

* On GitHub, create a branch `remote-conflict` and modify `utils.py` to add a function `foo()`. Don’t merge yet.
* Meanwhile, in your local `main`, pull changes (if any), then locally create `utils.py` and add a different function `bar()`, commit, and push to the same branch name `remote-conflict`.
* Observe the GitHub–CLI conflict on `git push` (“failed to push because the remote contains work that you do not”). Pull (or pull with merge), resolve, and push.

## Mini-Project

### “Open-Source Contribution Simulation”

* **Scenario**: Choose a mid-sized (non-trivial) open-source project in your area of interest (e.g., a JavaScript library, a Python utility). You will simulate a real open-source contribution.
* **Fork & Issue Selection**: Fork the project and pick an open issue labeled “good first issue” (or “help wanted”). If none exist, create your own issue describing a small doc fix or feature.
* **Work Locally**: Clone your fork, create a branch (e.g., `fix-docs`), implement changes (could be updating documentation, fixing a bug, or adding a tiny feature). Ensure you follow the project’s contribution guidelines (style, testing).
* **Testing & CI**: If the project has a test suite, run it locally. Document any failing tests and how you fixed them.
* **Open PR**: Push to GitHub, fill out the PR template, assign yourself as the assignee or request a reviewer. Engage in code review: respond to at least one reviewer comment (you can ask a classmate to be the reviewer).
* **Merge & Clean Up**: Once approved, if you have merge permissions, merge or wait for the maintainer. Delete your branch both locally (`git branch -d`) and remotely (`git push origin --delete fix-docs`).

