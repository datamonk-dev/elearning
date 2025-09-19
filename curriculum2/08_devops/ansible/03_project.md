## Smart Recipes (Variables & Handlers)

This is where your recipes go from static to-do lists to dynamic, intelligent scripts.

### Variables: The "Fill-in-the-Blanks"

Imagine you want to create a user, but you want to reuse the playbook for different usernames. You use a variable!

```yaml
---
- name: Create a new user with a variable
  hosts: local        # You can also give remote hosts which you need to list in inventory file.
  become: yes
  
  # Define your variables in the "vars" section.
  vars:
    new_username: "alice"

  tasks:
    - name: Create the user account
      user:
        name: "{{ new_username }}" # Use the variable with curly braces.
        state: present
```

Now, you can just change the `new_username` value in one place to create a different user!

Deep-dive into variables: [Variables in Ansible](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_variables.html)

### Handlers: The "Only If Needed" Tasks

Let's say you update a web server's configuration file. You need to restart the server for the change to take effect. But what if you run the playbook again and the file hasn't changed? You don't want to restart it for no reason.

A handler is a special task that only runs when it's notified by another task that a change was made.

```yaml
---
- name: A smart web server update
  hosts: local
  become: yes

  tasks:
    - name: Copy the new Nginx configuration
      copy:
        src: my-nginx.conf
        dest: /etc/nginx/nginx.conf
      notify: Restart Nginx # This "notify" message is the key.

  # Handlers live in their own special block.
  handlers:
    - name: Restart Nginx
      service:
        name: nginx
        state: restarted
```

With this setup, Nginx will only be restarted if the `my-nginx.conf` file was actually changed. It's smart and efficient!

Learn more about Handlers: [Handlers Official Documentation](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_handlers.html)

### Exercise: Enable Port 80 Using Firewalld

## Task for You:

1. Create an Ansible playbook named `firewalld_setup.yml`.

2. In the playbook:
   * Target the host group `myhosts`.
   * Use `become: yes` for privilege escalation.

3. Add a task to enable port `80/tcp` in firewalld:
   * Use the `firewalld` module.
   * Set the rule as `permanent: true`.
   * Set the state as `enabled`.
   * Notify a handler named `Reload firewalld`.

4. Add a handler named `Reload firewalld`:
   * Use the `service` module to reload the firewalld service.

5. Run the playbook on your target host(s).

6. Verify that port `80/tcp` is open on your host machine by running:
   ```bash
   sudo firewall-cmd --list-ports
   ```
   You should see `80/tcp` in the output.

### Submission guidelines

1. **GitHub Submission:**
   * Github repository containing all the ansible files.
   * Within `devops`, create a md file name `ansible_firewall_project`.
   * Push the screenshot of the output generated after running the playbook with the md or text file of your answer.
   * Push all changes to your GitHub repository.

2. **Screenshot Submission:**
   * If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.