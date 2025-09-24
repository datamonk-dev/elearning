# Project: Creating a VPC and an EC2 Instance

Now for the real fun! A single S3 bucket is cool, but most applications need a network and a server to run on. This project will be your chance to provision a more complex environment. Your goal is to create a new, separate directory and write your own Terraform code to achieve the following:

### Your Challenge:

Create a complete AWS environment with a **VPC** and a running **EC2 instance** inside it. You'll need to create several resources and link them together.

## Here's what you need to build:

1. **A Virtual Private Cloud (VPC):** Your own private, isolated network.
2. **A Public Subnet:** A section within your VPC where resources can access the internet.
3. **An Internet Gateway:** A doorway for traffic to flow in and out of your VPC.
4. **A Route Table:** A set of rules that tells your traffic where to go.
5. **A Security Group:** A virtual firewall that allows inbound SSH (port 22) traffic from anywhere.
6. **An EC2 Instance:** The actual virtual server that will run inside your VPC and be accessible via SSH. You'll need to define an AMI and an instance type, and you should use a key pair so you can securely connect to it.

Remember to follow the best practices we've learned: separate your code into `variables.tf`, `terraform.tfvars`, `main.tf`, and `outputs.tf` to keep things clean. Once you're finished, run your code to provision the infrastructure, and then use your SSH key to connect to your new server!

# Submission guidelines

## 1. GitHub Submission:
   * Github repository containing all the terraform files.
   * Within `devops`, create a md file name `terraform_vpc_project`.
   * Push the screenshot of the output generated after running the playbook with the md or text file of your answer.
   * Push all changes to your GitHub repository.

## 2. Screenshot Submission:
   * If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.