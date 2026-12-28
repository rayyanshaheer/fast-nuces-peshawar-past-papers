# 2022-final

# Question #5: CLO-4
Marks: [10] Time: [30 mins]

a. Write a YAML file for creating a pod that contains a single container and runs on a specific node labeled as “Hard Disk : SSD”.

b. Identify the problem in replica.yaml file.

```yaml
Replica.yaml
kind: ReplicaSet
apiVersion: apps/v1
metadata:
  name: myrs
spec:
  replicas: 3
  selector:
    matchLabels:
      tier: backend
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

# Question #6: CLO-5
Marks: [10] Time: [15 mins]

Compare container deployment with virtualized deployment in terms of developing a large complex application within the context of the following features:

- Continuous Development
- Loosely Coupled Application
- Separation of Concerns regarding Infrastructure

# Question #7: CLO-5
Marks: [20] Time: [25 mins]

a. Explain the concept of pull-request and forking in GitHub.

b. What do you understand about the Git merge conflict?

c. Discuss the significance of branches in Git.

d. Differentiate between working repository and staging area.

GOOD LUCK!
