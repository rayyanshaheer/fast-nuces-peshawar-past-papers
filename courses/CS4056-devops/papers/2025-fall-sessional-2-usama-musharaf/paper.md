# 2025-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Applied DevOps (SE4007) Sessional-II Exam  

Date: November 8th 2025  
Course Instructor(s): Usama Musharaf  
Total Time (Hrs): 1  
Total Marks: 40  
Total Questions: 5  



Attempt all the questions.  

**CLO 3: Deploy containerized Applications on kubernetes Cluster to ensure scalability, reliability, and maintainability.**  

---

**Q1: Write a YAML file to create a single Pod that runs two containers:** [Marks 10]  

- One container (app-writer) writes logs every 5 seconds to /data/logs/log.txt by using the command: → `command: ["sh", "-c", "while true; do date >> /data/logs/log.txt; sleep 5; done"]`  
- The second container (app-reader) continuously reads and prints the same log file by using the command: → `command: ["sh", "-c", "tail -f /data/logs/log.txt"]`  

---

**Q2: Consider a scenario wherein a service, equipped with a type load balancer, is associated with three pods, as illustrated in the figure below. In the event that any of the pod becomes excessively burdened, it becomes necessary to address this situation by implementing measures to restrict incoming traffic to this specific pod. Suggest your solution and write YAML files to handle this situation.** [Marks 10]  


![Diagram showing Frontend service (IP: 1.1.1.1) distributing traffic to three frontend pods (IPs: 2.1.1.1, 2.1.1.2, 2.1.1.3) under "Frontend components" box](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Frontend service<br>IP: 1.1.1.1] --> B[Frontend pod 1<br>IP: 2.1.1.1]
    A --> C[Frontend pod 2<br>IP: 2.1.1.2]
    A --> D[Frontend pod 3<br>IP: 2.1.1.3]
    style A fill:#f9f9f9,stroke:#333,stroke-width:1px
    style B fill:#f0f0f0,stroke:#333,stroke-width:1px
    style C fill:#f0f0f0,stroke:#333,stroke-width:1px
    style D fill:#f0f0f0,stroke:#333,stroke-width:1px
```

- The diagram is enclosed in a dashed box labeled "Frontend components".
- The "Frontend service" is represented as a cloud shape, indicating a logical abstraction or load balancer.
- Arrows from the service to each pod indicate traffic distribution.

</details>
  

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

---

**Q3:** You have a Kubernetes cluster with three nodes. You want to ensure that a pod named “frontend-pod” runs on every node in the cluster. Write a YAML file that ensures this behavior [Marks 7].

---

**Q4:** Suppose Your organization is running a big data analytics pipeline in Kubernetes. You need to process a large dataset that is divided into 5 independent data chunks, each requiring separate computation. [Marks 7].

You decide to use a Kubernetes that will:

- Run 5 Pods in parallel (one Pod for each data chunk).
- Ensure that each Pod runs only once and does not restart automatically after the tasks are completed.

Write a YAML file that meets all these requirements.

---

**Q5:** Differentiate between the following: [Marks 6]
- Liveness Probe and Readiness Probe
- ReplicaSet and DaemonSet
- Job and Cron Job
