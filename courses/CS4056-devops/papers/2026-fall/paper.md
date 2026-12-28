# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

b) A company deploys a MySQL database using Kubernetes. The database has three replicas, and each replica needs its own persistent storage. Should the company use Deployment or StatefulSet? Justify your answer with a solid reason.

Q5: Deploy a simple E-commerce Application on Kubernetes Cluster with two microservices product and order as shown in the given diagram: [Marks 15]  

![Diagram showing a user accessing two services: http://www.ecomerece.com/product → POD-1 and http://www.ecomerece.com/order → POD-2](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    USER[USER] -->|http://www.ecomerece.com/product| POD1[POD-1]
    USER[USER] -->|http://www.ecomerece.com/order| POD2[POD-2]
```

- The diagram shows a user interacting with two distinct services via HTTP URLs.
- Each URL maps to a separate POD (POD-1 for product, POD-2 for order).
- The arrows indicate direct communication paths from the user to each POD.

</details>


REQUIREMENTS:  

- Implement liveness probe in the two services.  
- Services should be accessible via above given paths.  

Write all YAML files to implement this solution based on the given requirements.

Q6: Briefly discuss how Horizontal Pod Autoscaling (HPA) works? Suppose you have a Deployment running 3 replicas of a web app. CPU usage suddenly spikes to 80% on all pods. The HPA is set for 50% target CPU. How many replicas will HPA scale to? [Marks 05]

CLO 4: Design and implement CI/CD pipelines using Jenkins and Automates the servers configuration using Ansible.

Q7: A software company wants to automate its application development process. Whenever a developer pushes code to a Git repository, Jenkins should automatically download the code, build the application, run tests, and deploy it to a server. Explain how Jenkins components (Controller, Agent, Job, Pipeline, Stages, Steps, and Plugins) work together to achieve this automation. [Marks 10]

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

CLO 4: Understand and apply containers and Kubernetes to deploy and manage applications in the cloud.

---

**Q5: Consider the given diagram:**  
[Marks 20]


![Diagram showing External Client → ALB (AWS Load Balancer) → Kubernetes Cluster containing AWS Load Balancer Controller (ingress Controller pod) → Ingress Resource → two Pods. The Ingress Resource also connects to an ingress Resource pod. The cluster contains two pods. The diagram illustrates the flow of traffic from external client through ALB to Kubernetes Ingress and then to backend pods.](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[External Client] --> B[AWS Load Balancer Controller (ingress Controller pod)]
    B --> C[Ingress Resource]
    C --> D[Pods]
    C --> E[Pods]
    B --> F[ingress Resource]
    G[Kubernetes Cluster] --> B
    G --> F
    G --> D
    G --> E
```

- The diagram shows traffic flow from an external client through the AWS Load Balancer Controller (ingress controller pod) to an Ingress Resource, which then routes to two backend Pods.
- The Kubernetes Cluster contains the controller pod, Ingress Resource, and the two Pods.
- There is a self-referential or redundant connection from the controller pod to another "ingress Resource" box, possibly indicating a configuration or monitoring loop.

</details>


---

a) A company deploys three microservices (frontend, product, and payment) in an AWS EKS cluster. The company wants users to access all three services through a single external entry point. [10]  

- What is the purpose of Kubernetes Ingress?  
- What is the role of AWS Load Balancer Controller in this scenario?

b) An organization deploys multiple applications on AWS EKS. Currently, each application requires a separate load balancer to handle external traffic. [10]  

- How can Kubernetes Ingress help reduce the number of load balancers?  
- Explain path-based and host-based routing.

---

GOOD LUCK!

---

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

after the system has gone live. On one occasion, the session store failed, and instead of denying access, the system allowed users to continue accessing protected resources. Later, patient data was leaked.

[Marks: 08]

Identify the security principles that have been violated in the scenario. For each principle you identify, briefly explain which part of the scenario demonstrates the violation.

CLO 2: Apply modern software development practices by using version control systems, containerization tools, and microservices.

Q4: Suppose you have a Git repository containing five features, and each feature was added in a separate commit:

- Commit A → Added Feature A
- Commit B → Added Feature B
- Commit C → Added Feature C
- Commit D → Added Feature D
- Commit E → Added Feature E

You are currently at Commit E. You execute: “git revert C”. During the conflict resolution, you select "Accept Both Changes" and complete the revert.

[Marks: 12]

Answer the following:
a) What happens to Feature C after executing git revert C?
b) Are Features A, B, D, and E affected?
c) How many commits will exist after the revert is successfully completed?
d) Does “git revert C” delete Commit C from Git history? Explain.
e) Assume that the effect of the revert is to remove Feature C while keeping all other features unchanged. How can you bring Feature C back?
f) If you bring Feature C back using Git, will the total number of commits increase again?

Q5: Ali knows that commit 9f3a2b1 is broken because the application displays a blank screen. He believes that an older commit, 1a2b3c4, from two weeks ago was working correctly, but he is not completely sure.

[Marks: 05]

He executed the following commands:

- git bisect start
- git bisect bad 9f3a2b1
- git bisect good 1a2b3c4

Git checks out a middle commit. When Ali runs the application at this commit, it displays a blank screen, so the middle commit is also broken.
a) What Git command should Ali run next to mark the current commit as broken?
b) What can happen to the bisect process if Ali accidentally marks a broken commit as good?

Fall 2026
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

CLO 3: Deploy containerized Applications on kubernetes Cluster to to ensure scalability, reliability, and maintainability.

---

**Q3: For each of the following situations, select the most appropriate Kubernetes controller (DaemonSet, Job, CronJob, or ReplicaSet). Justify your choice by explaining why it is more suitable than the other controllers. [Marks: 04]**

1. **Web API:** An application requires approximately five identical pods running across any available cluster nodes. Which controller should you use, and why?

2. **Node Metrics Agent:** A monitoring agent must run on every node in the Kubernetes cluster, including newly added nodes. Which controller is most appropriate, and why?

3. **Database Migration:** A one-time database migration task must execute, complete successfully, and stop without running continuously. Which controller should you choose, and why?

4. **Nightly Backup:** A database backup must run automatically every night at 2:00 AM. Which controller is best suited for this task, and why?

---

**Q4: Suppose the cluster has two nodes and the image is available to all nodes. You have a Docker image named as node-app of a web application that listens on port 3000. Write a Kubernetes YAML file so that if the node running the application crashes, the application can run on another available node. [Marks: 05]**

---

**Q5: A web application runs inside a container on port 8080. Sometimes, the application stops responding because of an internal deadlock, but the container remains in the running state. Write a Kubernetes Pod YAML file that: [Marks: 05]**

- Uses the image `my-web-app:v1`.
- Checks the `/health` endpoint on port 8080.
- Starts health checks after 20 seconds.
- Performs a health check every 10 seconds, with a timeout of 2 seconds.
- Restarts the container after three consecutive probe failures.

---

Fall 2025
Department of Computer Science

<!-- page 5 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

a) What happens to Commit D and Commit E after executing `git reset --hard C`?  
b) How many commits will be visible in the current branch after this operation?  
c) What is the difference between `git reset --hard C` and `git revert C`?  
d) Which Git command can be used to apply Commit X to the main branch?  
e) What happens if the changes introduced by Commit X conflict with the target branch?  

Q3: The developer writes the following Docker Compose file, but the application does not work correctly because of several configuration mistakes.  
[Marks 10]  

| services:                                                                 | db:                                                                 |
|---------------------------------------------------------------------------|---------------------------------------------------------------------|
| frontend-service:                                                         | image: mysql:8.0                                                  |
|   build: ./frontend                                                       | restart: always                                                   |
|   volumes:                                                                | volumes:                                                          |
|     - ./frontend:/var/www/html                                            |   - ./database:/var/lib/mysql                                     |
|   networks:                                                               | environment:                                                      |
|     - frontend-network                                                    |   MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}                     |
|                                                                           |   MYSQL_DATABASE: blogdb                                          |
| backend-service:                                                          | networks:                                                         |
|   build: ./backend                                                        |   - database-network                                              |
|   volumes:                                                                |                                                                     |
|     - ./backend:/usr/share/nginx/html                                     | networks:                                                         |
|   networks:                                                               |   frontend-network:                                               |
|     - backend-network                                                     |   backend-network:                                                |
|                                                                           |   database-network:                                               |

a) Identify the configuration mistakes in the given Docker Compose file.  
b) Write the corrected Docker Compose file so that all the services can communicate properly.  

CLO 3: Deploy containerized Applications on kubernetes Cluster to ensure scalability, reliability, and maintainability.  

Q4: Briefly answer the following:  
[Marks 10]  

a) A Kubernetes cluster has five worker nodes. The administrator wants Node 1 to run only Pods belonging to the database application. Other application Pods should not be scheduled on Node 1. How can we achieve this requirement? Explain.  

Fall 2026  
Department of Computer Science

<!-- page 6 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Q8:** Discuss the core components (workflow, events, jobs, steps, actions, and runners) of GitHub Actions. Explain with the help of an example the role of each component. [Marks 10]

**Q9:** A company manages five Linux servers and wants to automate the installation of Nginx, configure its settings, and start the service on all five servers. Explain how Ansible components (Inventory, Playbook, Plays, Tasks, Modules, Variables, and Handlers) work together to automate this process. [Marks 10]

---

-----------------------------GOOD LUCK!-----------------------------

Fall 2026  
Department of Computer Science

<!-- page 7 -->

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

Roll No  
Section  
Student Signature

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

<!-- page 8 -->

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
