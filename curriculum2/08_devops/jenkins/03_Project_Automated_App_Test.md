## Project: Automated App Test

You're ready for your final challenge! Let's combine everything you've learned to create a CI pipeline that automatically tests a web application.

**Your Mission**: Create a Jenkins pipeline that automatically tests a simple Node.js application whenever a change is pushed to its Git repository.

1. **Get the Code**: Go to this sample repository on GitHub: https://github.com/jenkins-docs/simple-node-js-react-npm-app. Fork it to your own GitHub account. This creates your own copy to work with.

2. **Create Your Jenkinsfile**: In your forked repository, create a new file named `Jenkinsfile`. This is where you'll define your pipeline. Your Jenkinsfile should have three stages:

   - **Stage 1: Checkout**: Use the `git` step to check out your repository's code.
   - **Stage 2: Install Dependencies**: This Node.js app uses npm. The command to install its dependencies is `npm install`. Use the `sh` step to run this command.
   - **Stage 3: Run Tests**: The command to run the app's tests is `npm test`. Use another `sh` step for this.

3. **Create the Jenkins Job**:
   - In Jenkins, create a new Pipeline job.
   - In the configuration, under the "Pipeline" section, choose "Pipeline script from SCM".
   - Select "Git" and enter the URL of your forked repository.
   - The "Script Path" should be `Jenkinsfile` (the default).

4. **Run and Verify**: Save the job and click "Build Now". Jenkins will now read the Jenkinsfile from your repository and run the stages. If everything is configured correctly, the build should be a success!

### Submission guidelines

## 1. GitHub Submission:
   * Github repository containing the application files and jenkinsfile.
   * Within `devops`, create a md file named `jenkins_automated_app`.
   * Push the screenshot of the console output generated after running the pipeline with the md or text file of your answer.
   * Push all changes to your GitHub repository.

## 2. Screenshot Submission:
   * If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.