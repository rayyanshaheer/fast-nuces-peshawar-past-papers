# 2023

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS/SE)-7  
**Semester:** Fall-2023  
**Time Allowed:** 3 hours  
**Course:** Cloud Computing (CS4075)  

**Examination:** Final  
**Total Marks:** 100 **Weightage:** 50%  
**Date:** 19 Dec 2023  
**Instructor Name:** Usama Musharaf  

---

**NOTE:** Attempt all questions.

---

## Question # 1: CLO-1  
**Marks: [10]** **Time: [20 mins]**

**Answer the following (Max 3 to 4 lines):**

a. Discuss the essential characteristics of cloud computing.  

b. Differentiate between cloud computing and cloud native computing.  

c. Discuss the essential components of serverless computing.  

d. Discuss the relationship of polylythic and polygot persistence principle with microservices architecture.

---

## Question # 2: CLO-2  
**Marks: [10]** **Time: [20 mins]**

a. Suppose you have a web application running on six Amazon EC2 instances, consuming about 45% of resources on each instance. You are using auto-scaling to make sure that six instances are running at all times. The number of requests this application processes is consistent and does not experience spikes. The application is critical to your business and you want high availability at all times. You want the load to be distributed evenly between all instances. You deployed three EC2 instances in one availability zone and three in another availability zone.

**What problem you can think of if Elastic Load Balancer is not attached to your auto-scaling group? Justify your answer with a solid reason.**

b. AWS Auto Scaling can help you optimize your utilization and cost efficiencies when consuming AWS services so you only pay for the resources you need. When demand drops, AWS Auto Scaling will automatically remove any excess resource capacity so you avoid overspending. Suppose in your application, you are using a target tracking scaling policy that scales out due to an alarm that is based on an AWS/EC2 metric (e.g. CPU-Utilization >= 60%). When the load increases the threshold (CPU-Utilization >= 60%), the auto-scaling group scales out, it is expected to scale out one instance but the auto-scaling group scales out three instances in short succession leading towards unnecessary resource utilization.

**What could be the possible reason for scaling out too fast? Justify your answer with a solid reason.**

<!-- page 2 -->

# Question # 3: CLO-3
Marks: [30] Time: [20 mins]

a. Differentiate between round robin, server load, and server connections load balancing strategy.

b. Discuss the significance of path-based routing. Can we host multiple microservices behind a single Application Load Balancer of AWS using listener rules and target groups with path-based routing?

c. In the case of a database connection failure during the startup of your application container, which probing technique of kubernetes you would use to handle such situation. Justify your answer with a strong evidence.

d. In a scenario where your application's memory usage spikes unexpectedly, leading to degraded performance, which probing technique of kubernetes you would use to handle such situation. Justify your answer with a strong evidence.

# Question # 4: CLO-4
Marks: [08] Time: [20 mins]

A volume with a name `shared-dir` is created at pod level to share a common space between containers. A container named as “container one” is mounted with the volume shared-dir. A file named as `mylog.txt` is placed in `cont-one` folder of container one. Modify the `Volumes.yaml` file by adding two more containers to access `mylog.txt` file.

## Volumes.yaml

```yaml
kind: Pod
apiVersion: v1
metadata:
  name: myvol
  labels:
    app: myapp
spec:
  volumes:
    - name: shared-dir
      emptyDir: {}
  containers:
    - name: container-one
      image: usama9876/firstdocker-app
      ports:
        - containerPort: 8080
      imagePullPolicy: IfNotPresent
      command: ["sh"]
      args: ["-c", "while true; do date >> /cont-one/mylog.txt; sleep 5; done"]
      volumeMounts:
        - name: shared-dir
          mountPath: /cont-one
```

<!-- page 3 -->

# Question #5: CLO-4
Marks: [08] Time: [25 mins]

Consider a persistent volume of 100 MB at cluster level, a formal request “persistent volume claim” is also given below. Your task is to write a YAML file to create a pod and mount a container space with cluster volume.

---

### persistentvolume.yaml

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv
spec:
  accessModes:
    - ReadWriteOnce
  capacity:
    storage: 100M
  hostPath:
    path: /tmp/pv
  storageClassName: abc
  persistentVolumeReclaimPolicy: Delete
```

---

### persistentvolumeclaim.yaml

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 100M
  storageClassName: abc
```

---

# Question #6: CLO-4
Marks: [08] Time: [25 mins]

Consider a scenario wherein a service, equipped with a type load balancer, is associated with three pods, as illustrated in the figure below. In the event that pod-3 becomes excessively burdened, it becomes imperative to address this situation by implementing measures to restrict incoming traffic to this specific pod. Write a YAML file to handle this situation.


![Diagram showing Frontend service (IP: 1.1.1.1) connected to three pods: Frontend pod 1 (IP: 2.1.1.1), Frontend pod 2 (IP: 2.1.1.2), Frontend pod 3 (IP: 2.1.1.3)](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Frontend service<br>IP: 1.1.1.1] --> B[Frontend pod 1<br>IP: 2.1.1.1]
    A --> C[Frontend pod 2<br>IP: 2.1.1.2]
    A --> D[Frontend pod 3<br>IP: 2.1.1.3]
```

- The diagram shows a service acting as a load balancer or abstraction layer for three backend pods.
- All connections are directed from the service to the pods, indicating traffic flow.
- The entire group is enclosed in a dashed box labeled "Frontend components".

</details>

<!-- page 4 -->

Question #7: CLO-5                                                                 Marks: [13] Time: [25 mins]

Consider the ReplicaSet.yaml file in which we have three pods created through replicas as shown in the figure given below.


![Diagram showing three frontend pods (IP: 2.1.1.1, 2.1.1.2, 2.1.1.3) connected to a frontend service (IP: 1.1.1.1) within a "Frontend components" box](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Frontend components
        A[Frontend pod 1<br>IP: 2.1.1.1]
        B[Frontend pod 2<br>IP: 2.1.1.2]
        C[Frontend pod 3<br>IP: 2.1.1.3]
        D[Frontend service<br>IP: 1.1.1.1]
    end
    D --> A
    D --> B
    D --> C
```

- The diagram shows a service (cloud-shaped) with IP 1.1.1.1 routing traffic to three pods (rectangular nodes) with IPs 2.1.1.1, 2.1.1.2, and 2.1.1.3.
- All components are enclosed in a dashed box labeled "Frontend components".
- Arrows indicate the service directs traffic to each pod.

</details>


**ReplicaSet.yaml**
```yaml
kind: ReplicaSet
apiVersion: apps/v1
metadata:
  name: myrs
spec:
  replicas: 3
  selector:
    matchLabels:
      tier: frontend
  template:
    metadata:
      labels:
        tier: frontend
    spec:
      containers:
      - name: rs-container
        image: abc123/first-docker-app
        ports:
        - containerPort: 80
```

a. A service is required to be attached with these pods. Write a YAML file for creating a service and a deployment with rolling-update strategy for the given replicaset.

---

Question #8: CLO-5                                                                 Marks: [13] Time: [25 mins]

Suppose we have a web application featuring a form containing various fields, name, education, and contact number. Users are required to submit data for these specified fields. Now, if the intention is to introduce a new mandatory field, specifically "CNIC", by modifying its corresponding image, the choice of strategy becomes crucial.

a. Which strategy would you opt for, and what are the compelling reasons behind your choice?

b. Additionally, if the rolling update strategy is selected, are there any potential implications or compromises on data consistency that need to be considered?

GOOD LUCK!
