# 2023-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS/SE)-7  
**Semester:** Fall-2023  
**Time Allowed:** 1 hour  
**Course:** Cloud Computing (CS4075)  

**Examination:** Sessional-II  
**Total Marks:** 30 **Weightage:** 15%  
**Date:** 13 Nov 2023  
**Instructor Name:** Usama Musharaf  

---

**NOTE:** Attempt all questions.

---

## Question # 1: CLO:2  
**Marks: [12]** **Time: [25 mins]**

a. Discuss the purpose of following health check parameters in the target group of load balancers.  

  1) Healthy Threshold  
  2) Unhealthy Threshold  
  3) Timeout  
  4) Interval  

b. Differentiate between autoscaling and load balancing? Also, comment which one is more useful to achieve scalability.

c. Differentiate between application and network load balancer?

d. Differentiate between target and security group?

---

## Question # 2: CLO:2  
**Marks: [8]** **Time: [15 mins]**

Suppose you have implemented a dynamic (target tracking scaling) policy and the metric value (CPU utilization) is set to 70% with 4 instances as shown below:


![Four boxes labeled EC2-1 to EC2-4, each with CPU Usage = 60%](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[EC2-1<br>CPU Usage = 60%] --> B[EC2-2<br>CPU Usage = 60%]
    B --> C[EC2-3<br>CPU Usage = 60%]
    C --> D[EC2-4<br>CPU Usage = 60%]
```

- Four rectangular nodes arranged horizontally, each labeled with an EC2 instance ID and its CPU usage.
- All nodes have identical content: "EC2-X" and "CPU Usage = 60%".
- Nodes are connected in sequence from left to right with directed arrows.
- No additional visual elements or annotations present.

</details>


a. As per the given CPU utilization what action the autoscaler group would initiate?

b. What problem you can think of if we set the cool-down time to 0 or 1 sec?

---

## Question # 3: CLO:3  
**Marks: [10]** **Time: [20 mins]**

You work for a software development company, and your team has developed a new web application using a combination of PHP and MYSQL. Your team is now tasked with dockerizing the entire application to ensure consistency, portability, and easy deployment across different environments.

a. Describe the steps you would take to dockerize this application [3].

b. Write a docker-compose.yaml file to containerize the application [7].  
  **Note:** Both services must be persistent.

---

**GOOD LUCK!**

---

Cloud Computing (CS4075)  
1
