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

# Ready for more?

Now that you've mastered the basics, you're ready to build more complex infrastructure like a VPC and an EC2 instance. This is a huge step in learning how to create the infrastructure for a full-stack application!

For a full guide on provisioning more aws resources like an EC2 instance and a VPC, you must visit [Terraform's official documentation](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/aws-create).