# 2026

# DevOps ([REDACTED])  
Applied DevOps ([REDACTED])  
Date: October 31st 2026  
Course Instructor(s)  
Usama Musharaf  

## Sessional-II Exam  
Total Time (Hrs): 1  
Total Marks: 24  
Total Questions: 5  



Attempt all the questions.  

---

**CLO 2: Apply modern software development practices by using version control systems, containerization tools, and microservices.**

---

**Q1:** A developer creates a MySQL database container using Docker and stores application records in the database. The application works correctly, and the records are accessible while the container is running. However, when the developer removes the container and creates a new one, all previously stored records are lost. [Marks: 04]  

- Identify the problem: Why might the database records be lost when the container is removed and recreated?  
- Propose a solution to ensure that database records remain available even if the container is stopped, removed, or recreated.  

---

**Q2:** A software company is deploying a three-tier application using Docker Compose. The application consists of three services: frontend, backend, and database (db). The company has the following networking requirements: [Marks: 06]  

- The frontend must communicate with the backend.  
- The backend must communicate with the database.  
- The frontend must not communicate directly with the database.  

Write a docker-compose file to show how you set a network for these three services.  

---

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

DevOps ([REDACTED])  
Applied DevOps ([REDACTED])  
Date: September 22nd 2026  
Course Instructor(s)  
Usama Musharaf

Sessional-I Exam  
Total Time (Hrs): 1  
Total Marks: 35  
Total Questions: 5

Roll No          Section          Student Signature

Attempt all the questions.

CLO 1: Explain the principles, lifecycle, and tools of DevOps, MLOps, and DevSecOps in modern software development.

Q1: A library system worked correctly on a developer’s laptop but failed on the production server, causing the payment service to be unavailable for three hours. The developers blamed the operations team, while the operations team blamed the developers. The product owner now wants the team to release new features without causing another outage.

[Marks: 05]

What is going wrong between the Development and Operations teams? Relate your answer to the problems that DevOps is designed to address.

Q2: A retail store deploys a machine learning (ML) model to predict what products users are likely to purchase. Data scientists train the model on their laptops and share the model files with backend engineers through Slack. The backend team then manually places the model file into the production API. After a major sale event, customer shopping behavior changes significantly, and the model’s predictions become inaccurate. The team also cannot reproduce the exact model that was running in production the previous month.

[Marks: 05]

Argument: The API team argues, “CI/CD tools already handles DevOps, so we do not need anything else for ML.”

Explain why this argument is incorrect. How does MLOps differ from DevOps?

Q3: A hospital website authenticates doctors when they log in and then stores the statement “this user is an admin” for the entire session. Other services trust this information without performing their own authorization checks. The application also uses a single database account that has permission to read and delete all data. Although the hospital has a firewall, input validation and security checks within the application are weak. Security testing is performed only once a year through a penetration test

Fall 2026
Department of Computer Science
