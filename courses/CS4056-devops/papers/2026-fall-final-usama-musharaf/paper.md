# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus

DevOps ([REDACTED])  
Applied DevOps ([REDACTED])  
Date: December 16th 2026  
Course Instructor(s)  
Usama Musharaf

Final Exam  
Total Time (Hrs): 3  
Total Marks: 90  
Total Questions: 9

Roll No          Section          Student Signature

Attempt all the questions.

CLO 1: Explain the principles, lifecycle, and tools of DevOps, MLOps, and DevSecOps to understand their role in modern software development.

Q1: Briefly answer the following: [Marks 10]
a) How do DevOps, MLOps, and DevSecOps improve software quality and reliability?
b) Why is continuous monitoring important in modern software systems?
c) How does an MLOps Pipeline solve Model Drift?
d) Name some commonly used tools in DevOps and MLOps.

CLO 2: Apply modern software development practices by using version control systems, containerization tools, and microservices.

Q2: A developer has made five commits: [Marks 10]
Commit A → Created the login page.
Commit B → Added user authentication.
Commit C → Added password recovery.
Commit D → Added user profile.
Commit E → Fixed UI bugs.

The developer is currently at Commit E and executes: git reset – hard C. Meanwhile, the developer creates another branch from Commit B. This branch contains two additional commits, X and Y. The developer wants to bring only Commit X into the main branch without merging the entire branch.

Fall 2026
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

a) What happens to Commit D and Commit E after executing `git reset --hard C`?  
b) How many commits will be visible in the current branch after this operation?  
c) What is the difference between `git reset --hard C` and `git revert C`?  
d) Which Git command can be used to apply Commit X to the main branch?  
e) What happens if the changes introduced by Commit X conflict with the target branch?  

Q3: The developer writes the following Docker Compose file, but the application does not work correctly because of several configuration mistakes.  
[Marks 10]  

```yaml
services:
  frontend-service:
    build: ./frontend
    volumes:
      - ./frontend:/var/www/html
    networks:
      - frontend-network

  backend-service:
    build: ./backend
    volumes:
      - ./backend:/usr/share/nginx/html
    networks:
      - backend-network

  db:
    image: mysql:8.0
    restart: always
    volumes:
      - ./database:/var/lib/mysql
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
      MYSQL_DATABASE: blogdb
    networks:
      - database-network

networks:
  frontend-network:
  backend-network:
  database-network:
```

a) Identify the configuration mistakes in the given Docker Compose file.  
b) Write the corrected Docker Compose file so that all the services can communicate properly.  

CLO 3: Deploy containerized Applications on kubernetes Cluster to ensure scalability, reliability, and maintainability.  

Q4: Briefly answer the following:  
[Marks 10]  

a) A Kubernetes cluster has five worker nodes. The administrator wants Node 1 to run only Pods belonging to the database application. Other application Pods should not be scheduled on Node 1. How can we achieve this requirement? Explain.  

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Q8:** Discuss the core components (workflow, events, jobs, steps, actions, and runners) of GitHub Actions. Explain with the help of an example the role of each component. [Marks 10]

**Q9:** A company manages five Linux servers and wants to automate the installation of Nginx, configure its settings, and start the service on all five servers. Explain how Ansible components (Inventory, Playbook, Plays, Tasks, Modules, Variables, and Handlers) work together to automate this process. [Marks 10]

---

-----------------------------GOOD LUCK!-----------------------------

Fall 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

b) A company deploys a MySQL database using Kubernetes. The database has three replicas, and each replica needs its own persistent storage. Should the company use Deployment or StatefulSet? Justify your answer with a solid reason.

Q5: Deploy a simple E-commerce Application on Kubernetes Cluster with two microservices product and order as shown in the given diagram: [Marks 15]  


![Diagram showing a USER accessing two pods via URLs: http://www.ecomerece.com/product → POD-1 and http://www.ecomerece.com/order → POD-2](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    USER[USER] -->|http://www.ecomerece.com/product| POD1[POD-1]
    USER[USER] -->|http://www.ecomerece.com/order| POD2[POD-2]
```

- The diagram shows a user interacting with two distinct pods via different URLs.
- POD-1 handles product-related requests, while POD-2 handles order-related requests.
- The URLs are explicitly labeled on the connecting arrows.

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
