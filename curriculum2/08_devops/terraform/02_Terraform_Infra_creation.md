# Your First Infrastructure: Create!

Okay, this is the fun part. We're going to create a super simple piece of infrastructure: an AWS S3 bucket.

## Important Prerequisite: Configure AWS Credentials

Before you can do anything, Terraform needs to know how to connect to your AWS account. Follow these steps:

1. Sign up for an AWS account (if you don't have one).
2. Go to the IAM (Identity and Access Management) service and create a new user.
3. Give that user programmatic access and attach the AdministratorAccess policy for now (we'll learn about better practices later!).
4. Download the user's access key ID and secret access key.
5. On your computer, install the AWS CLI. Then, open your terminal and run `aws configure` and paste your keys when prompted. This creates a local file that Terraform will automatically use.

## Step 1: The Configuration Files

In our first example, we put everything in a single main.tf file. That's great for getting started! But as your projects get bigger, it's a good practice to separate your code into different files for better organization and reusability.

We'll now organize our code into four common files:

- **main.tf**: Contains the core resource definitions.
- **variables.tf**: A place to declare all your input variables.
- **terraform.tfvars**: A place to specify the values for those variables.
- **outputs.tf**: Defines what information Terraform should "output" after it's done creating the infrastructure.

Create a new folder for this project, and inside it, create the following four files.

### File 1: variables.tf

This file acts like a list of "ingredients" your recipe needs. It tells Terraform what inputs to expect.

```hcl
variable "bucket_name" {
  description = "The name for the S3 bucket"
  type        = string
}

variable "aws_region" {
  description = "The AWS region to deploy the infrastructure to"
  type        = string
  default     = "us-east-1"
}
```

### File 2: terraform.tfvars

This is where you'll provide the specific values for your variables. Terraform automatically looks for a file with this name.

```hcl
bucket_name = "my-unique-first-terraform-bucket-123456789"
```

**One key thing**: S3 bucket names must be globally unique! So, please change `my-unique-first-terraform-bucket-123456789` to something that's totally unique to you. You can use a combination of your name, a random number, and the current date, for example.

### File 3: main.tf

This is where the magic happens. We'll now reference the variables we defined in variables.tf and terraform.tfvars.

```hcl
# This block configures Terraform to use the AWS provider
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# This configures the AWS provider with a region from the variable
provider "aws" {
  region = var.aws_region
}

# This is the resource we want to create: an S3 bucket
resource "aws_s3_bucket" "my_first_bucket" {
  bucket = var.bucket_name
}
```

### File 4: outputs.tf

Once Terraform has done its work, you might want to easily retrieve information about the resources it created. This file lets you do that.

```hcl
output "bucket_name" {
  description = "The name of the S3 bucket created by Terraform"
  value       = aws_s3_bucket.my_first_bucket.bucket
}
```

## Step 2: The Terraform Workflow

This is the standard set of commands you'll use constantly.

### 1. terraform init

This command initializes your working directory. It downloads the necessary provider plugins (in our case, the aws provider). Run this only once when you first start a new project.

```bash
terraform init
```

You should see a message saying "Terraform has been successfully initialized!"

### 2. terraform plan

This is a super important step! It performs a "dry run" and shows you exactly what Terraform is going to do. It won't make any changes, but it will tell you what resources it will create, modify, or destroy. You'll see output like `Plan: 1 to add, 0 to change, 0 to destroy`.

```bash
terraform plan
```

**Always, always, ALWAYS** run `terraform plan` before `terraform apply`.

### 3. terraform apply

This is the command that actually makes the changes to your cloud provider. It will show you the plan again and ask for your confirmation.

```bash
terraform apply
```

Type `yes` and hit Enter to confirm. You'll see Terraform creating the resource. It's a truly magical feeling to watch it work!

After it's done, you'll see the outputs we defined in outputs.tf displayed in your terminal. This is a great way to confirm everything worked as expected!

## Your Turn! Exercise 1: Create Your Own Bucket

Follow the steps above to create your own unique S3 bucket using the new file structure. Once it's complete, log into the AWS console and find the bucket. You'll see that it was created by Terraform!


# Manage Your Infrastructure

So, you've created your infrastructure, but what if you want to change it? With Terraform, you just update your code and re-apply!

## Step 1: The Power of State

After you ran `terraform apply`, Terraform created a file called `terraform.tfstate`. This file is your lifeline! It's a snapshot of the resources Terraform created and their configuration. This is how Terraform knows what's already built and what needs to change.

## Step 2: Making a Change

Let's modify our bucket to be private. In your `main.tf` file, add a `acl` attribute to the resource block, like this:

```hcl
# This is the resource we want to create: an S3 bucket
resource "aws_s3_bucket" "my_first_bucket" {
  bucket = var.bucket_name
  acl    = "private"
}
```

Now, run `terraform plan` again. You'll see an output that says "Plan: 0 to add, 1 to change, 0 to destroy." This shows Terraform's intelligence—it knows it just needs to update the existing resource, not create a new one!

Finally, run `terraform apply` and confirm. Terraform will update the bucket's permissions for you.

## Your Turn! Exercise 2: Change a Resource

Go back to your `main.tf` file and add a `tags` block to your S3 bucket resource. Then run `terraform plan` and `terraform apply` to see the changes.

```hcl
# Example tags block to add
tags = {
  Project     = "Terraform-Course"
  Environment = "Learning"
}
```

# Destroy Your Infrastructure

This is another command you'll love, but also one you should use with caution!

## The terraform destroy Command

If you want to completely tear down all the resources you've created in a given configuration, this is the command to use. It's the inverse of `terraform apply`.

```bash
terraform destroy
```

Terraform will once again show you a plan, but this time it will be a list of all the resources it's going to destroy. It will ask for confirmation before proceeding. Once you type `yes`, Terraform will remove all the resources it knows about.

## Your Turn! Exercise 3: Clean Up

Run the `terraform destroy` command for the bucket you just created. Confirm the action, and then check the AWS console to make sure the bucket is gone.