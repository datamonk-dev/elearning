# Building a Real Application: Adding Performance Layers

You've learned to create, manage, and even scale your servers. That's amazing! You can now create a whole fleet of web servers with a single command. But this leads to a couple of new questions:

- If you have three servers, which one should a user connect to?
- If each server is independent, how do they share data, like user accounts or product information?

To solve these problems, we need to move beyond a single layer of servers and start building a true, multi-layered application architecture.

### The Food Truck Empire: Beyond a Single Truck

Think of your current setup as a single, popular food truck. When you scaled out, you just parked two more identical food trucks next to it. Business is booming, but it's chaotic! Customers are bunched up around one truck while another is empty, and each truck has its own separate inventory of ingredients.

To build a real business, you need two new things: a manager out front to direct customers, and a central warehouse for all your ingredients.

- **A Traffic Director (Load Balancer)**: This is the manager who greets customers and sends them to the food truck with the shortest line. This keeps everything efficient and ensures no single truck gets overwhelmed.

- **A Central Warehouse (Database)**: Instead of each truck having its own tiny fridge, you build a massive, super-organized warehouse where all ingredients are stored safely. All trucks get their supplies from this one central source.

Let's build this with Terraform!

### The Traffic Director: An Application Load Balancer

In AWS, our "traffic director" is called an **Application Load Balancer (ALB)**. It sits in front of your EC2 instances and its only job is to distribute incoming user traffic evenly across all of them. If one of your servers fails, the load balancer sees that and immediately stops sending traffic to it, meaning your application stays online! This provides both performance and high availability.

To create this, you typically define three resources in Terraform:

- **`aws_lb`**: This creates the load balancer itself, giving you a single DNS name for users to connect to.
- **`aws_lb_target_group`**: This creates a logical group of your servers (e.g., the group of three EC2 instances you created).
- **`aws_lb_target_group_attachment`**: This is the glue that attaches each of your EC2 instances to the target group so the load balancer knows about them.

Now, instead of users connecting to server-1 or server-2, they all connect to `myapp.my-load-balancer.com`, and the ALB handles the rest.

### The Central Warehouse: A Dedicated Database

Right now, if a user creates an account on WebServer-1, that information doesn't exist on WebServer-2. This is a huge problem! The solution is to move the data layer out of the web servers and into its own dedicated, central system.

For this, we use a managed database service like **Amazon RDS (Relational Database Service)**. By creating a database resource, you're telling AWS you want a server that is highly optimized for one thing only: storing and retrieving data quickly and securely.

Your web servers, which are great at running your application code, no longer have to worry about the database. They are configured to connect to the central RDS database to fetch or store information.

```hcl
# A simplified example of an RDS database resource
resource "aws_db_instance" "my_app_database" {
  engine         = "mysql"
  instance_class = "db.t3.micro"
  # ... other configuration like username, password, etc.
}
```

This separation is the foundation of almost every modern web application. Your web layer can scale out to handle traffic, while your database layer can scale up to handle data.

### Project : Build a Two-Tier Architecture

This is a bigger challenge, but you're ready for it! Your goal is to put a load balancer in front of the servers you created in the last exercise.

1. Go back to your project where you created two EC2 instances using `count`.
2. Read the Terraform documentation for [`aws_lb`](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/lb) and [`aws_lb_target_group`](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/lb_target_group).
3. Add the necessary resources to your `main.tf` to create an Application Load Balancer.
4. Configure it to distribute traffic to the two EC2 instances you are already managing. (Hint: you will need to create a target group and attach your instances to it).

This is a huge step! Once you're done, you'll have a resilient, multi-server application fronted by a professional-grade load balancer.

# Submission guidelines

## 1. GitHub Submission:
   * Github repository containing all the terraform files.
   * Within `devops`, create a md file name `terraform_final_project`.
   * Push the screenshot of the output generated after running the terraform apply command with the md or text file of your answer.
   * Push all changes to your GitHub repository.

## 2. Screenshot Submission:
   * If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.
