# Ansible Role Task: Create a User Management Role

This is a beginner-friendly task to learn Ansible roles using only 3 files. Perfect for getting started!

## Task Overview

**Goal**: Create a simple role that manages users on Linux servers - creates users, sets up their home directories, and deploys a welcome message.

## Description:
1. **Create the 3 role files** as shown below
2. **Run the playbook** and see it create a user
3. **Modify the variables** in the playbook and run it again with a different username
4. **Check the generated README.txt** file in the user's home directory

### Step 1: Create the Role Structure

Create this simple directory structure:

```
my-first-role/
├── inventory.ini
├── user-management.yml
└── roles/
    └── user_manager/
        ├── tasks/
        │   └── main.yml
        ├── templates/
        │   └── welcome.txt.j2
        └── defaults/
            └── main.yml
```

### Step 2: Create Your Files

You need to create exactly **3 files** inside the role:

#### File 1: `roles/user_manager/defaults/main.yml`
Set up default variables for your role:

```yaml
---
# Default variables for user_manager role
username: "student"
user_shell: "/bin/bash"
welcome_message: "Welcome to your new Linux account!"
```

#### File 2: `roles/user_manager/tasks/main.yml`
Write the main tasks:

```yaml
---
- name: Create a new user
  user:
    name: "{{ username }}"
    shell: "{{ user_shell }}"
    create_home: yes
    state: present

- name: Deploy welcome message to user's home
  template:
    src: welcome.txt.j2
    dest: "/home/{{ username }}/README.txt"
    owner: "{{ username }}"
    group: "{{ username }}"
    mode: '0644'

- name: Display success message
  debug:
    msg: "User {{ username }} has been created successfully!"
```

#### File 3: `roles/user_manager/templates/welcome.txt.j2`
Create a template file:

```
{{ welcome_message }}

Hello {{ username }}!

This file was created automatically by Ansible on {{ ansible_date_time.date }}.

Your account details:
- Username: {{ username }}
- Shell: {{ user_shell }}
- Home Directory: /home/{{ username }}
- Server: {{ ansible_hostname }}
- OS: {{ ansible_distribution }}

Happy learning!
```

### Step 3: Create Supporting Files

#### Create `inventory.ini`:
```ini
[testservers]
remote_server_ip ansible_user=ubuntu ansible_ssh_private_key_file=~/Downloads/mykey.pem
```

#### Create `user-management.yml` (main playbook):
```yaml
---
- name: Manage users using our custom role
  hosts: testservers
  become: yes
  Ansible
  vars:
    username: "ansible_student"
    welcome_message: "Congratulations! You successfully used an Ansible role!"
  
  roles:
    - user_manager
```

### Step 4: Run Your Role

```bash
# Run the playbook
ansible-playbook -i inventory.ini user-management.yml

# Check if it worked
ls -la /home/ansible_student/
cat /home/ansible_student/README.txt
```
# Submission guidelines

## 1. GitHub Submission:
   * Github repository containing all the ansible files.
   * Within `devops`, create a md file name `ansible_final_project`.
   * Push the screenshot of the output generated after running the playbook with the md or text file of your answer.
   * Push all changes to your GitHub repository.

## 2. Screenshot Submission:
   * If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.