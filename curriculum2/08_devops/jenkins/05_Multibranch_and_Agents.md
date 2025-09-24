## One Pipeline to Rule Them All (Multi-branch Pipelines)

As your team grows, you'll have many developers working on different features in different branches (feature-a, bug-fix-123, etc.). Creating a separate Jenkins job for every single branch would be a nightmare to manage.

A Multi-branch Pipeline is a smarter type of job that solves this problem. It automatically discovers every branch in your repository that contains a Jenkinsfile and creates a pipeline for it.

Think of it like this: a standard pipeline job is a recipe for one dish. A multi-branch pipeline is a smart cookbook that automatically finds every recipe in your kitchen and knows how to cook it.

**Why It's a Game-Changer:**

**Automatic Job Creation**: New feature branches are automatically tested without any manual setup in Jenkins.

**Automatic Cleanup**: When a branch is deleted in Git, the corresponding pipeline job is automatically removed from Jenkins.

**Clean and Organized**: Your Jenkins dashboard stays tidy, showing only active branches.

**How to Set It Up**

From the Jenkins dashboard, click "New Item".

Give it a name (e.g., my-cool-app-multibranch) and select "Multibranch Pipeline".

In the configuration, under "Branch Sources", click "Add source" and choose "Git".

Enter your repository's URL.

Save the project.

Jenkins will now scan your repository, find every branch with a Jenkinsfile, and create a job for each one. It's truly set-it-and-forget-it automation!

To dive deeper, explore the official documentation on [creating a Multibranch Pipeline](https://www.jenkins.io/doc/book/pipeline/multibranch/).

### Building a Robot Army (Jenkins Agents)

Your main Jenkins server is like a manager—it's great at telling others what to do, but it shouldn't do all the heavy lifting itself. If you have many jobs running at once, your server will slow to a crawl.

Jenkins Agents (also called nodes or workers) are separate machines that connect to the Jenkins controller and do the actual work of running your pipelines.

Think of the Jenkins controller as the queen bee and the agents as the worker bees. The queen gives the orders, and the workers go out and execute them.

### Why Use Agents?

**Scalability**: Run dozens of jobs in parallel without slowing down the main server.

**Different Environments**: You can have a Windows agent to build a .NET app, a macOS agent to build an iOS app, and a Linux agent for your web services, all controlled by the same Jenkins manager.

**Isolation**: Keeps your main Jenkins server clean and secure, as the actual build processes happen elsewhere.

### How to Connect a New Agent (via SSH)

Let's walk through the most common method: connecting a new Linux machine to your Jenkins controller using SSH. This allows Jenkins to securely log in and run commands.

**Step 1: Prepare Your Agent Machine**

On the machine you want to use as an agent (e.g., a fresh Linux server):

**1. Install Java**
Jenkins agents are Java programs, so Java is a mandatory prerequisite.

```bash
# For Ubuntu/Debian
sudo apt update
sudo apt install default-jdk
```

**2. Create a Dedicated User (Recommended)**
For security, create a specific user that Jenkins will use to connect.

```bash
# This creates a user named 'jenkins' with a home directory
sudo useradd -m -s /bin/bash jenkins
```

**Step 2: Create the Node in Jenkins**

On your main Jenkins dashboard:

1. Go to **Manage Jenkins > Nodes**
2. Click **New Node** in the left sidebar
3. Enter a **Node name** (e.g., `linux-builder-01`)
4. Select **Permanent Agent**
5. Click **Create**

**Step 3: Configure the Agent Connection**

You'll now be on the configuration page for your new node. Fill out these key fields:

### Required Configuration Fields

1. **Remote root directory**: This is the workspace folder on the agent where Jenkins will store files. Enter a path like `/home/jenkins/agent`

2. **Labels**: This is the most important field for your pipelines. It's a tag you'll use to tell your `Jenkinsfile` which agent(s) to use. Enter `linux-builders` here

3. **Launch method**: Select **Launch agents via SSH**

4. **Host**: Enter the IP address or hostname of your agent machine

5. **Credentials**: This is how Jenkins will authenticate
   - Click the **Add** button > **Jenkins**
   - **Kind**: Select `SSH Username with private key`
   - **Username**: Enter `jenkins` (the user you created on the agent)
   - **Private Key**: Select `Enter directly` and paste the *private* SSH key (.pem file content)
   - Give it an **ID** and **Description** (e.g., `jenkins-agent-key`)
   - Click **Add**

6. **Host Key Verification Strategy**: For simplicity, you can start with **Non-verifying Verification Strategy**. This tells Jenkins to trust the host key of the agent it's connecting to

## Step 4: Launch and Verify

1. Click **Save**
2. You will be taken back to the Nodes list. Your new agent will appear with a red 'X' initially
3. Click on the agent's name and then click **Launch agent**. Jenkins will now attempt to connect
4. If the connection is successful, the logs will show "Agent successfully connected and online," and the status on the Nodes page will be "Idle." Your worker bee is now ready for orders!

### Using an Agent in Your Jenkinsfile

Once an agent is connected, telling your pipeline to use it is incredibly simple. You just need to specify its label in the agent section of your Jenkinsfile.

```groovy
pipeline {
    // This tells Jenkins to run this entire pipeline on any agent with the 'linux-builders' label.
    agent { label 'linux-builders' }

    stages {
        stage('Build on Linux') {
            steps {
                sh 'uname -a' // This will print the Linux kernel info of the agent.
            }
        }
    }
}
```

To dive deeper, explore the official guide on [using Jenkins agents](https://www.jenkins.io/doc/book/using/using-agents/).