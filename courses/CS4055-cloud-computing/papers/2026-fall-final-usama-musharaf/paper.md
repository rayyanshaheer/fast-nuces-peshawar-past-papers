# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Cloud Computing ([REDACTED])**  
**Final Exam**  

Date: December 18th 2026  
Course Instructor(s)  
Usama Musharaf  

Total Time (Hrs): 3  
Total Marks: 80  
Total Questions: 5  

Roll No ———— Section ———— Student Signature ————  

Attempt all the questions.  

---

**CLO 1: Understand the fundamentals of cloud and cloud-native computing.**

**Q1: Briefly answer the following:**  
[Marks 10]  

a) Explain the essential characteristics of cloud computing. Discuss the role of on-demand self-service, broad network access, resource pooling, rapid elasticity, and measured service.  

b) Differentiate between IaaS, PaaS, and SaaS. Explain each service model with a suitable real-world example.  

c) Differentiate between virtual machines and containers in terms of architecture, resource utilization, and isolation.  

d) What is serverless computing? Explain its working with a suitable example.  

---

**CLO 2: Apply fundamental concepts in cloud infrastructures to build and deploy cloud applications using any cloud platform.**

**Q2: Answer the following:**  
[Marks 10]  

a) What is a Virtual Private Cloud (VPC) in AWS? Explain the purpose of public and private subnets in a three-tier web application.  

b) Differentiate between Internet Gateway and NAT Gateway. Why might a private subnet require a NAT Gateway?  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

c) Explain the role of Security Groups in AWS. How would you configure security groups to allow communication between the presentation, application, and data tiers?  

d) An application running on an EC2 instance in a private subnet needs to download software updates and security patches from the internet. However, the instance should not be directly accessible from the internet. How can you provide internet access to this EC2 instance?  

Q3: Suppose you are designing a VPC for a multi-tiered web application in AWS. The application consists of a public-facing web tier, an application tier, and a database tier.  
[Marks 20]  

a. Can you describe the subnets you would create for each tier within the VPC, and explain your reasoning behind the subnet configurations?  

b. Your organization has several EC2 instances in a private subnet of a VPC that need to access the internet for software updates. How would you allow these instances to access the internet securely.  

c. Briefly explain the concept of route tables in AWS VPCs and provide an example of how you would configure route tables to direct traffic between subnets and the internet.  

d. How are Security Groups different from Network ACLs (Access Control Lists)?  

CLO 3: Understand and apply Terraform to automate cloud infrastructure deployment.  

Q4: A cloud engineer accidentally removes an EC2 instance manually from the AWS Management Console, even though it is still defined in the Terraform configuration.  
[Marks 20]  

a) What happens when the engineer runs terraform plan?  

b) How can Terraform identify the missing resource?  

c) Which command can be used to restore the infrastructure to match the configuration?  

d) Write Terraform code to create a security group that allows: SSH access on port 22, and HTTP access on port 80 from anywhere (0.0.0.0/0).  

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO 4: Understand and apply containers and Kubernetes to deploy and manage applications in the cloud.**

---

**Q5: Consider the given diagram:**  
[Marks 20]


![Diagram showing External Client → ALB (AWS Load Balancer) → Kubernetes Cluster containing AWS Load Balancer Controller (ingress Controller pod) → Ingress Resource → two Pods. The Ingress Resource also connects to another Ingress Resource, which in turn connects to two Pods. The Kubernetes Cluster also contains a separate Ingress Resource connected to a pod. All components are labeled.](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[External Client] --> B(ALB\n(AWS Load Balancer))
    B --> C[AWs Load Balancer Controller\n(ingress Controller pod)]
    C --> D[Ingress Resource]
    D --> E[Pods]
    D --> F[Pods]
    C --> G[ingress Resource]
    G --> H[Pods]
    C --> I[ingress Resource]
    I --> J[Pods]
```

- The diagram shows a flow from an external client through an ALB to a Kubernetes cluster.
- Within the cluster, the AWS Load Balancer Controller (ingress controller pod) manages multiple Ingress Resources.
- Each Ingress Resource routes traffic to one or more Pods.
- There are three Ingress Resources shown, each connected to one or more Pods.
- The Kubernetes Cluster boundary contains all components from the controller to the Pods.

</details>


---

**a)** A company deploys three microservices (frontend, product, and payment) in an AWS EKS cluster. The company wants users to access all three services through a single external entry point. [10]  
- What is the purpose of Kubernetes Ingress?  
- What is the role of AWS Load Balancer Controller in this scenario?  

**b)** An organization deploys multiple applications on AWS EKS. Currently, each application requires a separate load balancer to handle external traffic. [10]  
- How can Kubernetes Ingress help reduce the number of load balancers?  
- Explain path-based and host-based routing.  

---

GOOD LUCK!

---

Fall 2026  
Department of Computer Science
