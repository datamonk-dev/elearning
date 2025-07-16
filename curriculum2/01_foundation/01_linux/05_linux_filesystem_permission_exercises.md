### Reflect on This
Use these questions to think more deeply about the security and practical application of Linux permissions.

- **File vs. Directory Permissions:** The execute (x) permission has a very different meaning for a file than it does for a directory. Why is the execute permission essential for being able to navigate into a directory, even if you only want to read files within it?

- **The `777` Risk:** Giving a file or directory `777` permissions (`rwxrwxrwx`) is often used as a quick fix for permission errors, but it's a significant security risk. Describe a scenario on a web server where a single file with `777` permissions could allow an attacker to compromise the entire website.

- **Symbolic vs. Octal `chmod`:** You have a file with complex, specific permissions (`-rwx-w-r--`). You only want to add group execute permission without changing any other existing permissions. Why is using symbolic mode (`chmod g+x a_file.txt`) a safer and better choice here than trying to calculate the new octal number?

- **sudo's Power:** The document warns about using `sudo` with caution. Imagine you meant to type `rm -rf ./temp_files/` but accidentally typed `sudo rm -rf / temp_files/` (with a space after the /). What would this command do, and why does sudo make it so catastrophic?

- **Ownership for Collaboration:** You are the lead on a project. Why is changing the group ownership of the project directory (`sudo chown -R :developers project/`) a more secure and scalable way to manage team access than just giving 'others' read and write permissions?
---

### Project: Setting Up a Secure Shared Project Directory
This project simulates a real-world system administration task: creating a secure, shared directory for a new development team. You will create a new user, set up a project structure, and use `chown` and `chmod` to enforce a secure collaboration policy.

**Goal:** To create a project directory where the owner has full control, a specific group can contribute, and all other users have no access.

**Step 1: Create a Teammate's User Account**

To simulate a team environment, you'll first create a new user. This requires sudo.

1. Create a new user named `dev_user`. The `-m` flag creates their home directory.
```bash
sudo useradd -m dev_user
```

2. Set a password for `dev_user` so you can log in as them later. You will be prompted to enter and confirm a new password.
```bash
sudo passwd dev_user
```

**Step 2: Create the Project Environment**

Now, as your own user, create the project structure.

1. Navigate to your home directory (`cd ~`) and create the main project folder.

```bash
mkdir team_project
```
2. Create some files and a subdirectory within it.
```bash
touch team_project/README.md
echo "Team Project Plan" > team_project/README.md
mkdir team_project/src
touch team_project/src/app.js
```
**Step 3: Configure Ownership for Collaboration**

Set the file ownership to allow collaboration between you and `dev_user`.

1. Change the owner of the directory to yourself and the group to `dev_user`'s group (which is also named `dev_user` by default). The `-R` (recursive) flag applies this to all files and directories inside `team_project`. Replace `yourusername` with your actual username.
```bash
sudo chown -R yourusername:dev_user team_project/
```
**Verification:** Check the ownership of the files.

```bash
ls -l team_project/
```

The output should show `yourusername` as the owner and `dev_user` as the group.

**Step 4: Set Secure Permissions**

Now, enforce the security policy: owner and group can read/write, but only the owner can execute. Others have no access.

1. Use `chmod` with octal codes to set the permissions. `760` means:
- Owner (7): `rwx` (read, write, execute)
- Group (6): `rw-` (read, write)
- Others (0): `---` (no permissions)

```bash
chmod -R 760 team_project/
```
**Verification:** Check the new permissions.

```bash

ls -l team_project/            # +++
```
The output should show **drwxrw----** for the `src` directory and `-rwxrw----` for the files.

**Step 5: Test the Permissions**

1. **As Owner:** Try to create a file in the src directory. It should succeed.

```bash
touch team_project/src/test.js
rm team_project/src/test.js
```

2. As Teammate: Switch to the `dev_user` account.

```bash
su - dev_user              # +++
```
Enter the password you set for `dev_user`. Now, try to perform some actions.

```bash
# Navigate to the project directory (replace 'yourusername')
cd /home/yourusername/team_project/src/

# Try to read a file (should succeed)
cat app.js

# Try to create a file (should succeed)
touch feature.js

# Try to make a file executable (should fail, as group doesn't have execute)
chmod +x app.js                         # +++
```

3. Log out of the `dev_user` account to return to your own user session.

```bash
exit
```

**Step 6: Cleanup**

Finally, remove the user and project directory you created.

1. Delete the `dev_user` account and its home directory.

```bash
sudo userdel -r dev_user
```

Remove the project directory.

```bash
rm -rf team_project/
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