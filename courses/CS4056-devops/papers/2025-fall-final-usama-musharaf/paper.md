# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Applied DevOps (SE4007) Final Exam  
Date: December 31st 2025  
Course Instructor(s)  
Usama Musharaf  
Total Time (Hrs): 3  
Total Marks: 75  
Total Questions: 9  


Attempt all the questions.  

CLO 1: Explain the principles, lifecycle, and tools of DevOps, MLOps, and DevSecOps to understand their role in modern software development.  

Q1: An important service in production frequently experiences downtime due to deployment errors. Design a DevOps strategy to minimize downtime and improve deployment reliability, explaining how each stage of the DevOps lifecycle contributes. [Marks 05]  

CLO 2: Apply modern software development practices by using version control systems, containerization tools, and microservices.  

Q2: Discuss the core components (workflow, events, jobs, steps, actions, and runners) of Git Hub Actions. Explain with the help of an example the role of each component [Marks 10].  

Q3: You are required to deploy a microservices-based blogging application using Docker containers. The system consists of three services, each running in its own container:  

- User Service – A frontend web UI developed with HTML, CSS, and JavaScript.  
- Post Service – Backend logic developed in PHP that processes requests and communicates with the database.  
- Database Service – Stores application data in MySQL.  

Additional Requirements:  

- User Service communicates only with Post Service, not directly with Database.  

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

- Post Service communicates with Database.  
- All service must be persistent  

Write **docker file** for user service and post service and create a **docker-compose** file that satisfies all the above requirements. [Marks 10]  

CLO 3: Deploy containerized Applications on kubernetes Cluster to ensure scalability, reliability, and maintainability.  

Q4: Deploy a simple E-commerce Application on Kubernetes Cluster with two microservices product and order as shown in the given diagram: [Marks 15]  


![Diagram showing a user accessing two services: http://www.ecommerce.com/product (POD-1) and http://www.ecommerce.com/order (POD-2)](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    USER[USER] -->|http://www.ecommerce.com/product| POD1[POD-1]
    USER[USER] -->|http://www.ecommerce.com/order| POD2[POD-2]
```

- The diagram shows a user initiating two separate HTTP requests to different endpoints.
- Each request is directed to a distinct pod: POD-1 for product and POD-2 for order.
- The structure implies a microservices architecture where different services are hosted in separate pods.

</details>
  

REQUIREMENTS:  

- Implement liveness probe in the two services.  
- Services should be accessible via above given paths.  

Write all **YAML files** to implement this solution based on the given requirements.  

Q5: Briefly discuss how Horizontal Pod Autoscaling (HPA) works? Suppose you have a Deployment running 3 replicas of a web app. CPU usage suddenly spikes to 80% on all pods. The HPA is set for 50% target CPU. How many replicas will HPA scale to? [Marks 05]  

CLO 4: Design and implement CI/CD pipelines using Jenkins and Automates the servers configuration using Ansible.  

Q6: What Problem Does CodePipeline Solve? [Marks 05]  

Q7: How Ansible is different from Terraform. Provide a comparison. [Marks 05]  

Fall 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

CLO 5: Implement Cloud-Native DevOps practices.  

---

**Q8:** Write down steps for containerizing an application using Elastic Container Service (ECS). [Marks 08]  

**Q9:** Consider the given terraform code and answer the following questions. [Marks 12]  

- What does the ingress rule in the security group allow?  
- What will Terraform do when count = 3 is specified in the aws_instance resource?  
- What are the security risks of allowing SSH from 0.0.0.0/0?  

```text
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# Security Group allowing SSH
resource "aws_security_group" "ssh_sg" {
  name        = "allow-ssh"
  description = "Allow SSH inbound"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "ubuntu_ec2" {
  ami             = "ami-04b70fa74e45c3917"
  count           = 3
  instance_type   = "t2.micro"
  key_name        = "my-demo-key"
  vpc_security_group_ids = [aws_security_group.ssh_sg.id]

  tags = {
    Name = "Ubuntu-Terraform"
  }
}

output "public_ip" {
  value = [for instance in aws_instance.ubuntu_ec2 : instance.public_ip]
}
```

---

Fall 2025  
Department of Computer Science
