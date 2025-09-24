## Expanding Your Toolbox (Plugins)

Jenkins's real power comes from its massive ecosystem of plugins. Think of plugins like apps for your smartphone—they add new features and capabilities. There's a plugin for almost everything: integrating with Docker, sending Slack notifications, scanning for security vulnerabilities, and much more.

### How to Manage Plugins

1. On the Jenkins dashboard, go to **Manage Jenkins > Plugins**.
2. You'll see four tabs:
   - **Updates**: Shows if any of your installed plugins have a new version.
   - **Available**: A huge list of all the plugins you can install.
   - **Installed**: A list of the plugins you currently have.
   - **Advanced**: For more complex settings.

Take a moment to browse the "Available" tab. Search for "GitHub" or "Slack" to see what's out there. Installing a plugin is as simple as checking a box and clicking "Install."

Learn more about plugins: https://www.jenkins.io/doc/book/managing/plugins/

## The Many Ways to Start a Pipeline (Build Triggers)

So far, you've been the one telling your pipelines when to run by clicking "Build Now." But a true automation butler should know when to start working on its own. Triggers are the events that tell a Jenkins job it's time to run.

Let's explore the most common ways to kick off your automation.

### 1. Manual Trigger ("On-Demand")

This is the one you already know! Clicking "Build Now" is a manual trigger.

**Analogy**: It's like pushing the button on your coffee machine. You get a coffee exactly when you ask for it.

**When to use it**: Perfect for testing your pipeline, running a one-time task, or for deployments that require manual approval.

### 2. Scheduled Trigger ("The Alarm Clock")

This trigger runs your job on a schedule you define, like an alarm clock.

**Analogy**: Setting an alarm to wake you up at 7 AM every weekday. The job runs at a specific time, regardless of anything else.

**When to use it**: Ideal for repetitive maintenance tasks. For example:

Running a full suite of system tests every night.

Generating a weekly report.

Performing a daily backup of a database.

**How to configure it**: In your job configuration, check "Build periodically" and provide a schedule in cron format (e.g., H 2 * * * means run every night at 2 AM).

You can visit [crontab](https://crontab.guru/) website to see and do experiment on how to generate cron format.

### 3. SCM Polling Trigger ("Are we there yet?")

With this trigger, Jenkins repeatedly checks your source code repository (like Git) on a schedule to see if there are any new commits.

**Analogy**: A child in the back of a car asking "Are we there yet?" every five minutes. Jenkins keeps asking Git, "Is there new code yet?"

**When to use it**: When your version control system (like an old, private Git server) cannot send webhooks. It's a fallback option.

**How to configure it**: Check "Poll SCM" and provide a schedule (e.g., H/5 * * * * to check every five minutes).

**The Downside**: This method is inefficient because it creates many unnecessary checks, and there's a delay between when the code is pushed and when the build starts. This leads us to the best method...

### 4. Webhook Trigger ("The Doorbell")

This is the most popular and efficient way to achieve true Continuous Integration. Instead of Jenkins asking for changes, your Git provider (like GitHub) tells Jenkins about changes the moment they happen.

**Analogy**: A doorbell. GitHub rings the bell on your Jenkins server the moment someone pushes new code. Jenkins hears the ring and immediately answers the door by starting a build.

**When to use it**: This is the standard for modern CI. You want instant feedback every time code is pushed.

**How to configure it**:

**In Jenkins**: Check the "GitHub hook trigger for GITScm polling" option in your job's configuration.

**In GitHub**: Go to your repository's Settings > Webhooks. Add a new webhook and point its "Payload URL" to http://your-jenkins-server/github-webhook/.

### 5. Upstream Trigger ("The Domino Effect")

This trigger allows you to chain your jobs together. You can configure a job to start automatically as soon as another job (the "upstream" job) has finished successfully.

**Analogy**: A line of dominoes. When the first domino (Job A) successfully falls, it triggers the next one (Job B) to fall, and so on.

**When to use it**: For creating complex workflows. For instance, after your backend API code (Job A) is successfully built and tested, you can automatically trigger the build for the frontend application (Job B) that depends on it.

**How to configure it**: In the configuration for Job B, check "Build after other projects are built" and enter Job A in the "Projects to watch" field.

To dive deeper, explore the official documentation on [managing Jenkins](https://www.jenkins.io/doc/book/managing/).