# rescued-fb

National University of Computer and Emerging Sciences  
Peshawar Campus  


![My ICT Portfolio layout with About Me, My Skills, and navigation buttons](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[My ICT Portfolio] --> B[About Me]
    A --> C[My Skills]
    B --> D["Hello! I am {Your Name}, a student of ICT. I love designing and coding websites using HTML, CSS, Flexbox, and Grid."]
    C --> E["HTML | CSS | Flexbox | Grid Layout"]
    A --> F[Navigation Buttons]
    F --> G[Home]
    F --> H[About]
    F --> I[Projects]
    F --> J[Contact]
    F --> K[Resume]
    B --> L[Image 1]
    C --> M[Image 2]
    B --> N[Image 3]
    C --> O[Image 4]
    L --> P[Image 1]
    M --> Q[Image 2]
    N --> R[Image 3]
    O --> S[Image 4]
    style A fill:#f9f9f9,stroke:#333,stroke-width:2px
    style B fill:#f9f9f9,stroke:#333,stroke-width:2px
    style C fill:#f9f9f9,stroke:#333,stroke-width:2px
    style F fill:#f9f9f9,stroke:#333,stroke-width:2px
    style D fill:#f9f9f9,stroke:#333,stroke-width:2px
    style E fill:#f9f9f9,stroke:#333,stroke-width:2px
    style G fill:#ccc,stroke:#333,stroke-width:1px
    style H fill:#ccc,stroke:#333,stroke-width:1px
    style I fill:#ccc,stroke:#333,stroke-width:1px
    style J fill:#ccc,stroke:#333,stroke-width:1px
    style K fill:#ccc,stroke:#333,stroke-width:1px
    style L fill:#f9f9f9,stroke:#333,stroke-width:2px
    style M fill:#f9f9f9,stroke:#333,stroke-width:2px
    style N fill:#f9f9f9,stroke:#333,stroke-width:2px
    style O fill:#f9f9f9,stroke:#333,stroke-width:2px
    style P fill:#f9f9f9,stroke:#333,stroke-width:2px
    style Q fill:#f9f9f9,stroke:#333,stroke-width:2px
    style R fill:#f9f9f9,stroke:#333,stroke-width:2px
    style S fill:#f9f9f9,stroke:#333,stroke-width:2px
```

- The diagram represents a portfolio layout with a header, two main content sections (About Me, My Skills), and a vertical navigation bar on the left.
- The navigation bar contains five buttons: Home, About, Projects, Contact, Resume.
- The "About Me" section includes a text paragraph and two images (Image 1, Image 3).
- The "My Skills" section lists skills and includes two images (Image 2, Image 4).
- A footer is implied with "Created by {Your Name} | Roll No: {Your Roll Number} | © 2023", but not included in the diagram structure.
- The layout is visually divided into a 2x2 grid for images, with a thick black cross separating the quadrants.

</details>


---

Q3 Student Information System (15 marks)  
You are the data entry operator for the college admission cell. You are required to create a database to manage student records for the new semester.

**Tasks:**

1. Create a Database named CollegeDB.

2. Create a Table named Students with the following schema:  
   - RollNo (Short Text. Set as Primary Key)  
   - FullName (Short Text)  
   - DateOfBirth (Date/Time)  
   - City (Short Text)  
   - Scholarship (Yes/No)

3. Data Entry: Create a Form using the Form Wizard to enter 5 dummy records.  
   - Constraint: Ensure at least 2 students are from "Lahore" and 2 have the Scholarship checked.

4. Create a Query:  
   - Create a query named qry_LahoreStudents.  
   - Show only the FullName and RollNo of students who live in "Lahore".

5. Create a Report:  
   - Generate a report named rpt_AllStudents showing all fields.  
   - Group the records by City.

---

Q4 Define the Waterfall SDLC model and explain its phases in the correct sequential order. Discuss one major advantage and one major disadvantage of this model. Also draw the diagram. (10 marks)

---

Fall 2025  
Department of Software Engineering

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Parallel and Distributed Computing (CS3006)**  
**Sessional-I Exam**  
Date: September 22, 2026  
Course Instructor(s): Dr. Ali Sayyed, M. Zulqarnain  
Total Time (Hrs): 1  
Total Marks: 40  
Total Questions: 2  


Do not write below this line.  
Attempt all the questions.  

---

**CLO 1: Demonstrate understanding of various concepts involved in parallel and distributed systems**  
**2*10 = 20 Marks**  
**Estimated time 30 Min**

---

**Question 1**

**A.** Consider a one-dimensional array computation (Assume N=16 and 4 processors):

```cpp
for (int i = 1; i < N-1; i++)
    B[i] = A[i-1] + A[i] + A[i+1];
```

i.  Propose a data decomposition in which each processor receives a contiguous portion of B. [3]  
ii. Show exactly which elements of A each processor needs to access. [3]  
iii. Draw a dependency graph for the computation of B[3], B[4], B[5], B[6] [4]  

**B.** Suppose pipelining is used to achieve Instruction Level Parallelism (ILP) on a CPU. The following piece of code is executed on the CPU:

```cpp
float x[1000], y[1000], z[1000];

...

for (i = 0; i < 1000; i++)
    z[i] = x[i] + y[i];
```

i.  If each stage of the pipeline takes 3 milliseconds, calculate the total time required to complete all 1000 iterations of the "for" loop. [5]  
ii. Draw a pipeline execution table showing only the last seven iterations of the "for" loop. Mention which of the instructions are in the waiting, pipeline and completed stage. [5]

<!-- page 3 -->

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
