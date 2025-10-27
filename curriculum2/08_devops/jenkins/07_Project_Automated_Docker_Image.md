# Project: The Automated Docker Image Factory

Create an advanced Jenkins pipeline that automatically builds a Docker image for a web application and publishes it to a public registry (Docker Hub) every time a change is pushed to the main/master branch.

### Part 1: Prerequisites (The Setup)

Before you even touch Jenkins, you'll need a few things ready:

- **A Docker Hub Account**: If you don't have one, sign up for a free account at [hub.docker.com](https://hub.docker.com). This is where you'll store your public container images.

- **A Jenkins Agent with Docker**: Your pipeline will be running Docker commands. The main Jenkins server shouldn't have these tools installed directly. You must have a Jenkins Agent configured with Docker installed and the Jenkins user added to the docker group.

- **The Application Code**: Fork the same [Node.js application](https://github.com/jenkins-docs/simple-node-js-react-npm-app) from the first project. We will add a Dockerfile to it.

### Part 2: The Dockerfile

In the root of your forked repository, create a new file named `Dockerfile` (no extension). Your first task is to write the instructions to containerize the Node.js app.

**Hint**: A basic Node.js Dockerfile will need to:

- Start from an official node base image (e.g., `FROM node:18-alpine`).
- Set a working directory inside the container.
- Copy `package.json`.
- Run `npm install`.
- Copy the rest of your application code.
- Expose the application's port (`EXPOSE 3000`).
- Define the command to run the application when the container starts (`CMD ["npm", "start"]`).

### Part 3: Jenkins Configuration

- **Manage Secrets**: Go to **Manage Jenkins > Credentials**. Add your Docker Hub username and password as a new "Username with password" credential. Give it a memorable ID, like `dockerhub-credentials`. You must not write your password in your Jenkinsfile!

- **Create the Jenkins Job**: Create a new Multi-branch Pipeline job and connect it to your forked GitHub repository.

### Part 4: The Jenkinsfile

Now, create or modify your Jenkinsfile. It should be smart and efficient.

- **Agent**: Specify that this pipeline must run on your agent that has Docker installed (e.g., `agent { label 'docker-agent' }`).

- **Environment**: Define an environment variable for your Docker Hub username to keep your pipeline clean (e.g., `environment { DOCKERHUB_USER = 'your-username' }`).

- **Stages**: Your pipeline should have the following stages:

  - **Checkout**: Checks out the code.
  
  - **Build Docker Image**: This stage will run the `docker build` command. You should tag the image with your Docker Hub username and a version (e.g., `sh "docker build -t ${DOCKERHUB_USER}/my-node-app:latest ."`).
  
  - **Publish Docker Image**: This is the trickiest part.
    - Use the `withCredentials` block to securely access your Docker Hub credentials by their ID.
    - Inside the block, run a shell command to log in to Docker Hub using the credentials.
    - After logging in, run the `docker push` command to publish your image.

- **Branch Logic**: This entire pipeline should only run when changes are pushed to the main branch. (Hint: Use a `when { branch 'main' }` or `when { branch 'master' }` condition on your entire pipeline or on the "Publish" stage).

### Submission guidelines

## 1. GitHub Submission:
   * Github repository containing the application files and Dockerfile.
   * Within `devops`, create a md file name `jenkins_docker_image_factory`.
   * Push the screenshot of your dockerhub repositories and the console output generated after running the pipeline with the md or text file of your answer.
   * Push all changes to your GitHub repository.

## 2. Screenshot Submission:
   * If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.