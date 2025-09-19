## The Efficiency Master (Loops in Ansible)

Remember in the last module when you had to write a separate task for every package you wanted to install? Let's fix that. Loops let you repeat the same action with a list of different items.

### The Basic Loop

This is the most common use case: doing the same thing to a list of items.

```yaml
---
- name: Install multiple packages efficiently
  hosts: webservers
  become: yes
  tasks:
    - name: Install essential tools
      package:
        name: "{{ item }}" # 'item' is a special variable that holds the current list item.
        state: present
      loop:
        - git
        - curl
        - vim
        - htop
```

Look at that! One task just did the work of four. That's clean, efficient automation.

To dive deeper, explore the official [Ansible documentation on Loops](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_loops.html).

## The Decision Maker (Conditionals in Ansible)

Not every task should run on every server. Sometimes you need Ansible to think: "Should I do this here, or skip it?" Conditionals give your automation a brain using the `when` statement.

### The when Statement

The `when` statement lets you run a task only if a certain condition is true.

```yaml
---
- name: A playbook that makes decisions
  hosts: all
  become: yes
  tasks:
    - name: Shut down ancient Debian servers
      command: /sbin/shutdown -h now
      # This task will ONLY run on servers that are Debian version 8.
      when: ansible_distribution == "Debian" and ansible_distribution_major_version == "8"

    - name: Install a memory-hungry app
      package:
        name: elasticsearch
        state: present
      # This task ONLY runs if the server has more than 4GB of RAM.
      when: ansible_memtotal_mb > 4000
```

Conditionals are the key to building powerful, resilient playbooks that can handle any situation. For a deeper dive, the official Ansible documentation on conditionals is an excellent resource.

To dive deeper, explore the official [Ansible documentation on Conditionals](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_conditionals.html).

### Exercise: The Cross-Platform Specialist 

It's time to put your skills to the test with a real-world scenario! Different servers run different operating systems, but your automation should be smart enough to handle them all.

## Objective

Your goal is to write a **single Ansible playbook** that correctly installs the Apache web server on two different types of Linux systems:

1. A **RedHat-based** system (like CentOS, Fedora, or RHEL), which uses the `httpd` package and the `yum` package manager.
2. A **Debian-based** system (like Ubuntu), which uses the `apache2` package and the `apt` package manager.

This exercise will test your understanding of Ansible **facts**, **conditionals**, and using the correct **modules** for the job.