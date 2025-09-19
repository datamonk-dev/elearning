## Setting Up Your Kitchen (Installation)

Every chef needs a kitchen. Your kitchen is the main computer where you'll write and run your Ansible recipes from. We call this the **control node**.

Let's get it set up. It's easier than you think!

### For Linux (Ubuntu/Debian):

```bash
sudo apt update
sudo apt install ansible -y
```


### Your First Magic Word: The ping Command

Let's make sure Ansible is ready to listen. We'll run a simple command to check if it can communicate with your own computer (localhost).

```bash
# This isn't a network ping! It's Ansible's way of saying "hello."
ansible localhost -m ping
```

If you see a friendly green "pong" message, celebrate! You've successfully set up your automation command center.

## The Address Book & The To-Do List

Ansible works with two fundamental files:

1. **Inventory**: Your address book. It tells Ansible which computers to work on.
2. **Playbook**: Your to-do list. It tells Ansible what to do on those computers.

### The Inventory: Who Are We Talking To?

An inventory is a simple text file. Let's create one named `inventory.ini`.

```ini
# You can group your servers. This is super useful later on!
[webservers]
server1.example.com
server2.example.com

[databases]
db1.example.com

# For now, we'll just work on our own machine.
[local]
localhost ansible_connection=local
```

### The Playbook: What's the Plan?

A playbook is a YAML file where you list your tasks. It's like a recipe, with each step clearly defined.

```yaml
---
# A "play" is a set of tasks run against a set of hosts.
- name: My First Real Playbook
  hosts: local # This tells Ansible to look at the [local] group in our inventory.
  
  # The "tasks" section is your list of instructions.
  tasks:
    - name: Use the debug module to print a message
      debug:
        msg: "Ansible is ready to follow my orders!"
```

Don't worry about running this just yet. The key takeaway is: **Inventory says WHERE, Playbook says WHAT**.


### Your Box of Tools (Common Modules)

Modules are the tools Ansible uses to get things done. There's a module for almost everything. You don't need to know them all, just the most common ones.

- **package**: Installs software (apt on Ubuntu, yum on CentOS, etc.).
- **service**: Starts, stops, and restarts system services.
- **copy**: Copies files from your control node to your target machines.
- **template**: Copies files, but can fill in blanks using variables (super powerful!).
- **file**: Manages files and directories (create, delete, set permissions).
- **user**: Creates, modifies, or deletes user accounts.

Think of them like kitchen utensils: you have a knife for chopping, a whisk for mixing, and an oven for baking. You just pick the right tool for the job.

Take a look on these modules: [Ansible Built-in Modules](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/add_host_module.html)

### Writing Your First Recipe

Time to get our hands dirty! Let's write a simple playbook that actually does something.

**Our Goal**: Create a directory and place a welcome file inside it.

First, create your `inventory.ini` file as we did above. Then, create a new file named `first-playbook.yml`.

```yaml
---
- name: Create a welcome kit on our server
  hosts: local
  become: yes # "Become" the superuser (root/admin) to perform these tasks.

  tasks:
    - name: Create a new directory for our project
      file:
        path: /tmp/my-first-ansible-project # The location of the new folder.
        state: directory # We want to make sure it's a directory.
        mode: '0755' # Set the file permissions.

    - name: Create a welcome file inside our new directory
      copy:
        content: "Congratulations! You just ran your first useful Ansible playbook."
        dest: /tmp/my-first-ansible-project/welcome.txt # The full path for the new file.
```

## Let's Run It!

```bash
# --ask-become-pass will prompt for your sudo/admin password.
ansible-playbook -i inventory.ini first-playbook.yml --ask-become-pass
```

After it runs, check if it worked!

```bash
cat /tmp/my-first-ansible-project/welcome.txt
```

You should see your welcome message. See? You told the computer what to do, and it did it. That's automation!