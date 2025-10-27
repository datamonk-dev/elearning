## Setting Up Your Workshop (Installation)

Every butler needs a place to work. Let's get your Jenkins workshop set up on your Ubuntu machine.

Jenkins is a Java application, so the first step is always to have Java installed. The installation process involves adding the official Jenkins repository to your system and then installing it like any other package.

Because the steps can change slightly with new releases, the absolute best way to install Jenkins is to follow the official, up-to-date guide. It's clear and always has the latest commands.

> **For detailed instructions, follow the [official Jenkins installation guide for Ubuntu](https://www.jenkins.io/doc/book/installing/linux/#debianubuntu).**

Once you finish the installation, you'll be able to access Jenkins in your web browser, usually at `http://localhost:8080`. The guide will walk you through the initial setup, including creating your first admin user. Take your time with this step, and don't worry about installing all the suggested plugins at first—we can add them later!

### Your First Tour (Exploring the Jenkins UI)

Welcome to the Jenkins dashboard! It might look a little intimidating at first, but let's break down the main areas. Think of this as the control panel for your robot butler.

1. **Main Dashboard**: This is your home screen. It lists all your automation jobs (we'll create one soon!).

2. **Build Executor Status**: This shows what Jenkins is currently working on. Each "executor" is like one of the butler's hands—it can only do one job at a time.

3. **Build Queue**: If all the "hands" are busy, new jobs will wait here in a line.

4. **Manage Jenkins**: This is the master settings area. You'll come here to install plugins, configure security, and manage the system.

Take a few minutes to click around. You can't break anything! Getting comfortable with the UI is a great first step.

### Your First Task (Creating a Freestyle Project)

Let's give our butler its very first, simple instruction. In Jenkins, the easiest way to do this is with a Freestyle project. Think of it as telling the microwave to "cook for 30 seconds"—a direct, simple command.

**Our Goal**: Create a job that prints "Hello from my first Jenkins job!"

1. From the Jenkins dashboard, click "New Item" on the left.
2. Give your item a name, like `hello-world`.
3. Select "Freestyle project" and click "OK".
4. You're now on the configuration page. Scroll down to the "Build Steps" section.
5. Click "Add build step" and choose "Execute shell".
6. In the text box that appears, type your command:

```bash
echo "Hello from my first Jenkins job!"
```

7. Click "Save".

You've just created your first job! To run it, go to the job's page and click "Build Now" on the left.

After a few seconds, a build number (like #1) will appear in the "Build History". Click on it, then click "Console Output" to see the result of your commands.

**Congratulations!** You just successfully ran your first automated job.

### The Modern Way (Introduction to Jenkins Pipeline)

Freestyle projects are great for simple tasks, but modern software development requires more complex, multi-step processes. For this, we use Jenkins Pipeline.

**What's the difference?**

- **Freestyle**: Like using the buttons on a microwave. You click around in the UI to configure your job.
- **Pipeline**: Like writing a recipe. You define all the steps of your job in a text file.

This "recipe" is called a **Jenkinsfile**. It lives with your application's code in your Git repository. This approach is called **Pipeline as Code**, and it's the standard for modern automation.

### Basic Pipeline Syntax

A Jenkinsfile is written in a simple, easy-to-read syntax.

```groovy
// A Jenkinsfile always starts with 'pipeline'
pipeline {
    // 'agent any' means this can run on any available Jenkins machine.
    agent any

    // 'stages' is the main container for all the work.
    stages {
        // A 'stage' is a distinct part of your process, like "Build" or "Test".
        stage('Build') {
            // 'steps' are the actual commands to run in a stage.
            steps {
                echo 'This is the building stage...'
            }
        }
        stage('Test') {
            steps {
                echo 'This is the testing stage...'
            }
        }
        stage('Deploy') {
            steps {
                echo 'This is the deploying stage...'
            }
        }
    }
}
```

This will all click in our next hands-on chapter. Don't worry about memorizing this right now!

> To learn more, the [official Pipeline Syntax documentation](https://www.jenkins.io/doc/book/pipeline/syntax/) is an excellent resource.

### Your First Real Pipeline

Let's create a pipeline that does something real: checking out code from a Git repository and running a command.

**Our Goal**: Create a pipeline that clones a Git repository and lists its contents.

1. From the Jenkins dashboard, click "New Item".
2. Give it a name, like `my-first-pipeline`.
3. Select "Pipeline" and click "OK".
4. Scroll down to the "Pipeline" section.
5. Instead of writing the code in a Jenkinsfile for now, we'll paste it directly into the "Script" text box. This is great for learning.
6. Copy and paste the following code. Replace the url with a link to any public Git repository you have (or use this sample one).

```groovy
pipeline {
    agent any

    stages {
        stage('Checkout Code') {
            steps {
                // This command tells Jenkins to clone a Git repository.
                git url: 'https://github.com/jenkins-docs/simple-java-maven-app', branch: 'master'
            }
        }
        stage('List Contents') {
            steps {
                // This is a simple shell command to see what was checked out.
                sh 'ls -la'
            }
        }
    }
}
```

7. Click "Save", then "Build Now".

Check the "Console Output" for your build. You'll see Jenkins connecting to GitHub, cloning the repository, and then printing the list of files. You've just created a true CI pipeline!