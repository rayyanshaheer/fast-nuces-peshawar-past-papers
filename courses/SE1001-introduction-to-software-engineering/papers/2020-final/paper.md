# 2020-final

v. `java.util.EventListener` is a marker interface (an interface without any methods) that all listeners in Java should implement where listener is a class containing methods that are invoked when certain actions happen. [2]

vi. `JScrollPane` provides a scrollable view of a lightweight component. `JScrollPane(Component view)` is a constructor. This constructor creates a `JScrollPane` that displays the contents of the specified component, where both horizontal and vertical scrollbars appear whenever the component's contents are larger than the view. [2]

Q.2 Consider an Employee Attendance System (ETS) in a small to medium sized business company with 10 to 100 employees. It has interfaces to company’s other software modules i.e. Human Master which serves the human resource units and Wage Master which serves the wages unit. The system produces several reports and online queries.

Following is the Data Flow Diagram of the system.


![Data Flow Diagram of Employee Tracking System (ETS) showing INPUT (Employees (Attendance Clock), Human Resources unit), OUTPUT (Employees, Human Resources unit, Wages-Master System), and processing steps (Processing Attendance Records, Processing Reports and Queries, Processing Employees' Input Records) with data flows including Employee Attendance File, Employee Attendance Query, Attendance Warning Letter, Daily Attendance Query, Daily Attendance Exception Query, Monthly Attendance Report, Monthly Attendance Exception Report, Monthly Attendance List for Wages, and Employee Records from Human-Master System](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph INPUT
        A[Employees (Attendance Clock)]
        B[Human Resources unit]
    end

    subgraph OUTPUT
        C[Employees]
        D[Human Resources unit]
        E[Wages-Master System]
    end

    F[Processing Attendance Records]
    G[Processing Reports and Queries]
    H[Processing Employees' Input Records]
    I[Human-Master System]

    A --> F
    B --> F
    F --> J[Employee Attendance File]
    J --> G
    G --> C[Employee Attendance Query]
    G --> C[Attendance Warning Letter]
    G --> D[Daily Attendance Query]
    G --> D[Daily Attendance Exception Query]
    G --> D[Monthly Attendance Report]
    G --> D[Monthly Attendance Exception Report]
    G --> E[Monthly Attendance List for Wages]
    I --> H[Employee Records]
    H --> J[Employee Attendance File]
```

- The diagram shows a data flow from INPUT sources (Employees via Attendance Clock and Human Resources unit) through three processing steps to OUTPUT destinations (Employees, Human Resources unit, and Wages-Master System).
- The central data store is the "Employee Attendance File", which is updated by "Processing Attendance Records" and "Processing Employees' Input Records", and queried by "Processing Reports and Queries".
- All outputs from "Processing Reports and Queries" are directed to either Employees or Human Resources unit, except for "Monthly Attendance List for Wages", which goes to the Wages-Master System.

</details>


Fig. 1 Data Flow Diagram of Employee Tracking System (ETS)

<!-- page 2 -->

i. Identify all Information Domain Values in the above diagram. Mention their names along with their counts. [5]

ii. Find below the table for the complexity levels of different Information Domain Values. Choose any complexity level for each of the identified Information Domain Value and then determine the count total. [1]

| Rating | EO | EQ | EI | ILF | ELF |
| --- | --- | --- | --- | --- | --- |
| Low | 4 | 3 | 3 | 7 | 5 |
| Average | 5 | 4 | 4 | 10 | 7 |
| High | 6 | 5 | 6 | 15 | 10 |

EO - External Outputs  
EQ – External Queries  
EI – External Inputs  
ILF – Internal Logical Files  
ELF – External Logical Files  


![Complexity Levels for Information Domain Values](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| Rating   | EO | EQ | EI | ILF | ELF |
|----------|----|----|----|-----|-----|
| Low      | 4  | 3  | 3  | 7   | 5   |
| Average  | 5  | 4  | 4  | 10  | 7   |
| High     | 6  | 5  | 6  | 15  | 10  |

</details>


The highlighted numbers are the value adjustment factors for factor 1 to 14 (Fi).

| S.No | Subject | Grade |
| --- | --- | --- |
| 1 | Requirement for reliable backup and recovery | 0 1 2 3 4 **5** |
| 2 | Requirement for data communication | 0 1 2 3 4 **5** |
| 3 | Extent of Distributed Processing | 0 1 2 3 4 **5** |
| 4 | Performance Requirements | 0 1 2 3 4 **5** |
| 5 | Expected operational environment | 0 1 2 3 4 **5** |
| 6 | Extent of online data entries | 0 1 2 3 **4** 5 |
| 7 | Extent of multi-screen or multi-operation online data input | 0 1 **2** 3 4 5 |
| 8 | Extent of online updating of master files | 0 1 **2** 3 4 5 |
| 9 | Extent of complex inputs, outputs, online queries and files | 0 1 2 3 **4** 5 |
| 10 | Extent of complex data processing | 0 1 2 3 **4** 5 |
| 11 | Extent that currently developed code can be designed for reuse | 0 1 2 **3** 4 5 |
| 12 | Extent of conversion and installation included in the design | 0 1 **2** 3 4 5 |
| 13 | Extent of multiple installations in an organization and variety of Customer organizations | 0 1 2 3 4 **5** |
| 14 | Extent of change and focus on ease of use | 0 1 2 3 4 **5** |


![Value Adjustments Factors](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| S.No | Subject | Grade 0 | Grade 1 | Grade 2 | Grade 3 | Grade 4 | Grade 5 |
|------|---------|---------|---------|---------|---------|---------|---------|
| 1    | Requirement for reliable backup and recovery | 0 | 1 | 2 | 3 | 4 | 5 |
| 2    | Requirement for data communication | 0 | 1 | 2 | 3 | 4 | 5 |
| 3    | Extent of Distributed Processing | 0 | 1 | 2 | 3 | 4 | 5 |
| 4    | Performance Requirements | 0 | 1 | 2 | 3 | 4 | 5 |
| 5    | Expected operational environment | 0 | 1 | 2 | 3 | 4 | 5 |
| 6    | Extent of online data entries | 0 | 1 | 2 | 3 | 4 | 5 |
| 7    | Extent of multi-screen or multi-operation online data input | 0 | 1 | 2 | 3 | 4 | 5 |
| 8    | Extent of online updating of master files | 0 | 1 | 2 | 3 | 4 | 5 |
| 9    | Extent of complex inputs, outputs, online queries and files | 0 | 1 | 2 | 3 | 4 | 5 |
| 10   | Extent of complex data processing | 0 | 1 | 2 | 3 | 4 | 5 |
| 11   | Extent that currently developed code can be designed for reuse | 0 | 1 | 2 | 3 | 4 | 5 |
| 12   | Extent of conversion and installation included in the design | 0 | 1 | 2 | 3 | 4 | 5 |
| 13   | Extent of multiple installations in an organization and variety of Customer organizations | 0 | 1 | 2 | 3 | 4 | 5 |
| 14   | Extent of change and focus on ease of use | 0 | 1 | 2 | 3 | 4 | 5 |

</details>


iii. Calculate the function points (FP) of the system in question using the formula [2]  
$$
\text{FP} = \text{count total} \times [0.65 + 0.01 \times \sum(F_i)]
$$  
Assume that the past project data for a software development group indicates that

3

<!-- page 3 -->

- One FP translates into 60 lines of object-oriented source code  
- 12 FPs are produced for each person-month of effort  
- An average of three errors per function point are found during analysis and design reviews  
- An average of four errors per function point are found during unit and integration testing  

iv. Determine, on the basis of the past data,  

a. Approximately how many lines of code this system will have? [1]  

b. If the development team of this system comprises 3 developers, in how much time the system can be developed? [1]  

c. How many errors, in total, the system can have? [1]  

Q.3 Consider the function signature `double calSine(int degree)`. This function takes an integer value representing a measurement in degrees and returns the trigonometric ratio of sine for that value. Identify testing partitions for this example and derive a set of tests for the given function. [6]  

Q.4 A legacy system, developed in an old programming language, has been in use in an organization for a very long time. The legacy system has undergone many changes and the requests for changes are still coming up. The system has high business value for the organization and is critical to the daily business requirements. You have studied that different options exist for the management of legacy systems.  
i. Which option, do you think, is the most feasible for managing this legacy system? Justify your answer. [3]  
ii. Give reasons for not choosing each of the other options for the legacy system management. [3]  

Q.5 You have developed a library management system for a university library. It is a scientific library whose purpose is to provide university members with scientific literature. Now you are hired to develop a specialized library system for a research institute where the information gathering, documentation, training, and consulting tasks are a few of the responsibilities of this library system. Moreover, the city mayor has announced that he is soon going to set up a state-of-the-art city library whose library management system will be developed by the best in the field (of course that is you). The purpose of this city library will be to provide all citizens of the city and the surrounding areas with literature and media for personal education and training. You, after having studied the subject of software engineering, are now aware of different approaches for software reuse.  
i. Which among them will be the most suitable approach here and why? [2]  
ii. Draw the architecture of the library system in such a way that it supports reuse. [3]  

Q.6 Consider the following statement. “The project manager wants to improve the timeliness of change request processing during the maintenance phase of the lifecycle of a system.”  
i. Identify the goal, process, viewpoint and the quality issue in the above statement. [3]  
ii. What questions may be asked to achieve this goal? [2]  
iii. What metrics can you identify within those questions? [2]  

Q.7 Give short answers to the following questions.  
i. Is refactoring a form of maintenance? Give reasons for your answer. [2]  

4

<!-- page 4 -->

ii. Consider a large-sized software system being maintained by a large organization. The system is continuously evolving. The management of the organization decides to allocate more staff to speed up the development during the evolution process. Based on your knowledge of the evolution of large systems, do you think that increasing the development team size would speed up the process? Justify your answer with reasons. [2]

iii. What is meant by “inversion of control” in web application frameworks? Provide references for your answer. [2]

iv. Why the object oriented paradigm failed to support effective reuse? How components differentiate from objects in ensuring reuse? [2]

v. The development of different standard for components has hindered the uptake of Component Based Software Engineering (CBSE). Why? [2]

5
