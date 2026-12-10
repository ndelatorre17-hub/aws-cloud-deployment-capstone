# aws-cloud-deployment-capstone
AWS capstone project deploying a web application using EC2, Elastic Beanstalk, and CloudFormation.

Project Overview

This project demonstrates three ways to deploy the same web application using Amazon Web Services (AWS):

Amazon EC2: Deployed using a Launch Template, Application Load Balancer (ALB), and Auto Scaling Group.

AWS Elastic Beanstalk: Deployed as a load-balanced environment with multiple EC2 instances.

AWS CloudFormation: Used Infrastructure as Code (IaC) to create the application infrastructure from a template.


AWS Services Used

Amazon EC2

Application Load Balancer (ALB)

EC2 Auto Scaling

AWS Elastic Beanstalk

AWS CloudFormation

Amazon CloudWatch

Amazon S3



Repository Structure

app/ – Python Flask application and dependencies.

ec2/ – EC2 Launch Template user data script.

evidence/ – Screenshots of deployments, testing, and cleanup.

capstone-cfn.yaml – CloudFormation infrastructure template.

AWS-Capstone-Architecture.drawio – Editable architecture diagram.

AWS-Capstone-Architecture.png – Architecture diagram image.

## Architecture Diagram

![AWS Capstone Architecture](AWS-Capstone-Architecture.png)


How to Deploy

1. EC2 Deployment

Create a Launch Template with the EC2 user data script.

Configure a Target Group and Application Load Balancer.

Create an Auto Scaling Group across two Availability Zones.

Configure target tracking scaling and a CloudWatch CPU alarm.

2. Elastic Beanstalk Deployment

Upload the Python application and its dependencies.

Create a load-balanced Elastic Beanstalk environment.

Configure instance capacity and deploy application versions.

3. CloudFormation Deployment

Upload capstone-cfn.yaml to AWS CloudFormation.

Configure the required parameters.

Create the stack and use its WebsiteURL output to access the application.


Monitoring and Testing

The EC2 deployment used a CloudWatch CPU utilization alarm with a threshold above 70%. The Auto Scaling Group was also tested by terminating an instance and verifying that a replacement was launched.

All three deployment methods were tested to confirm that the web application was accessible.

Cleanup

After testing, I deleted the CloudFormation stack, terminated the Elastic Beanstalk environment, deleted its associated S3 bucket, and removed the EC2 Auto Scaling Group, load balancer, target group, and launch template. I also checked that no project EC2 instances or load balancers remained.

AI Use Note

I used ChatGPT as a learning and troubleshooting assistant during this project. It helped explain AWS concepts, guide console configuration, and troubleshoot deployment issues.
