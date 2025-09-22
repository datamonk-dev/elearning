# What about HCP Terraform?

You might have heard of Terraform Cloud, or more recently, HCP (HashiCorp Cloud Platform) Terraform. While we've been using the CLI on our local machine, HCP Terraform is a hosted service that can handle your Terraform workflow for you and your team.

Think of the local CLI as your personal tool, and HCP Terraform as a collaborative workspace. It offers features like:

- **Remote State Management:** Safely store your `terraform.tfstate` file in a central location, preventing conflicts when multiple people work on the same project.
- **Team Collaboration:** Share configurations, manage permissions, and enforce policies.
- **Run Automation:** Automatically run plans and applies from a web interface or a Git repository.

For now, the local CLI is all you need to master, but keep HCP Terraform in mind for when you start collaborating on larger projects!

**Deep Dive into HCP Terraform:** [HCP Terraform](https://developer.hashicorp.com/terraform/tutorials/cloud-get-started/cloud-sign-up)

### Knowledge Check

1. What command do you run to see what Terraform will do *before* making any changes?
2. What is the name of the file Terraform uses to keep track of the resources it manages?
3. What command downloads the necessary plugins (providers) for your project?
4. What is the purpose of a "provider" in a Terraform configuration?
5. Which command safely removes all the infrastructure managed by your current configuration?

### Additional Resources to Deep Dive In

Congratulations on completing the first part of your journey! You've learned the core concepts and the fundamental commands. To keep the momentum going, here are some great places to continue your learning:

### The Official Terraform AWS Tutorials
This is the absolute best place to go next. HashiCorp's official tutorials are fantastic and will guide you in managing more complex AWS resources.

**Link:** https://developer.hashicorp.com/terraform/tutorials/aws

### The Terraform Registry
This is where you'll find a massive library of pre-built "modules" and "providers" for pretty much every service you can imagine, from cloud providers to monitoring tools.

**Link:** https://registry.terraform.io/

### Official Terraform Documentation
The ultimate source of truth for all things Terraform.

**Link:** https://developer.hashicorp.com/terraform/docs

Keep practicing, and don't be afraid to experiment. You've got this!