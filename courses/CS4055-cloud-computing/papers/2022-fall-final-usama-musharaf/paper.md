# 2022-fall-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS/SE)-7  
**Semester:** Fall-2022  
**Time Allowed:** 3 hours  
**Course:** Cloud Computing (CS4075)  
**Examination:** Final  
**Total Marks:** 100 **Weightage:** 50%  
**Date:** 24 Dec 2022  
**Instructor Name:** Usama Musharaf  

---

**NOTE:** Attempt all questions.

---

## Question #1: CLO-2  
**Marks:** [10] **Time:** [20 mins]

a. Discuss the importance of a virtual private cloud (VPC). Also, discuss the features that help you to configure a VPC.

b. Differentiate between internet gateway and NAT gateway.

---

## Question #2: CLO-2  
**Marks:** [10] **Time:** [20 mins]

Suppose you have implemented a dynamic (target tracking scaling) policy and the metric value (CPU utilization) is set to 70% with 4 instances as shown below:


![Four boxes labeled EC2-1 to EC2-4, each with CPU Usage = 60%](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[EC2-1<br>CPU Usage = 60%] 
    B[EC2-2<br>CPU Usage = 60%] 
    C[EC2-3<br>CPU Usage = 60%] 
    D[EC2-4<br>CPU Usage = 60%] 
```

- Four rectangular nodes arranged horizontally, each labeled with an EC2 instance ID and its CPU usage.
- All nodes are identical in structure and content, with no connecting edges or hierarchy.
- The diagram represents a static state of four EC2 instances, each at 60% CPU utilization.

</details>


a. As per the given CPU utilization what action the autoscaler group would initiate?

b. How can we identify faulty EC2 instances in autoscaling?

c. What problem you can think of if we set the warm-up time to 0 or 1 sec?

---

## Question #3: CLO-3  
**Marks:** [30] **Time:** [40 mins]

a. Discuss the significance of path-based routing. Also, comment on the use of path-based routing in a network load balancer.

b. Can we host multiple microservices behind a single application load balancer using listener rules and target groups with path-based routing? Give a solid reason.

c. Differentiate between round robin, server load, and server connections load balancing strategy.

d. Discuss the role of Kubernetes in developing large-scale applications.

e. Comment on the creation of pods using the replica set in achieving reliability.

---

## Question #4: CLO-4  
**Marks:** [10] **Time:** [30 mins]

a. Write down the steps for containerizing an application using docker. Also, discuss the purpose of docker-compose.

b. Write a docker-compose.yaml file to containerize a microservices-based application developed with PHP and MySQL.
