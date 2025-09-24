## Making Your Jobs Interactive (Parameters)

Sometimes you want a job to be flexible. For example, maybe you want to deploy to a server but want to choose which server (staging or production) when you click "Build."

Parameters allow you to make your jobs interactive. They prompt the user for input, which you can then use inside your pipeline.

Think of it like ordering a coffee. Instead of a job that only makes "black coffee," you create a parameterized job where you can choose the type (latte, espresso), size (small, large), and milk (yes, no) each time you run it.

### Using Parameters in Your Jenkinsfile

You define the parameters you want at the top of your pipeline.

```groovy
pipeline {
    agent any

    // This block defines the input fields that will appear when you click "Build".
    parameters {
        string(name: 'SERVER_HOSTNAME', defaultValue: 'test.example.com', description: 'Which server should we deploy to?')
        choice(name: 'ENVIRONMENT', choices: ['staging', 'production'], description: 'Which environment?')
        booleanParam(name: 'RUN_TESTS', defaultValue: true, description: 'Should we run the tests first?')
    }

    stages {
        stage('Deploy') {
            steps {
                // You can access the user's input using the 'params' object.
                echo "Deploying to the ${params.ENVIRONMENT} environment on server ${params.SERVER_HOSTNAME}"
                
                // You can also use parameters in conditionals.
                sh 'echo "Running tests..."'
                
            }
        }
    }
}
```

To dive deeper, explore the official documentation on [handling parameters in a pipeline](https://www.jenkins.io/doc/book/pipeline/jenkinsfile/).

### The Secret Keeper (Managing Secrets)

Your pipelines will often need to use sensitive information like passwords, API tokens, and SSH keys. It is a huge security risk to write these directly in your Jenkinsfile! If you do, your secret is saved forever in your source control history for anyone to see.

Jenkins has a secure, built-in password manager called the Credentials Manager.

Think of it like this: you wouldn't write your bank PIN on a sticky note and leave it on your desk. You keep it somewhere secure. Jenkins Credentials are that secure place for your pipeline's secrets.

### How to Use Credentials Securely

**Store the Secret**: Go to Manage Jenkins > Credentials. Here you can add a new secret (like a "Secret text" for an API key or "Username with password"). Give it a unique, memorable ID (e.g., my-github-api-token).

**Use it in Your Pipeline**: In your Jenkinsfile, you use a special withCredentials block. This block securely loads your secret into an environment variable that only exists while the block is running.

```groovy
pipeline {
    agent any
    stages {
        stage('Publish to Artifactory') {
            steps {
                // This block safely accesses the secret. Jenkins will mask it in all console logs.
                withCredentials([string(credentialsId: 'artifactory-api-key', variable: 'ARTIFACTORY_TOKEN')]) {
                    // Inside this block, a temporary environment variable named $ARTIFACTORY_TOKEN exists.
                    sh 'curl -H "Authorization: Bearer $ARTIFACTORY_TOKEN" -T my-app.jar https://artifactory.example.com/libs-release'
                }
            }
        }
    }
}
```

This is the professional and secure way to handle secrets in Jenkins.

To dive deeper, explore the official guide on [using credentials in Jenkins](https://www.jenkins.io/doc/book/using/using-credentials/).

