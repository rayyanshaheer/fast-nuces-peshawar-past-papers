# legacy-unsorted

**Question 6: Write queries for the following statements using the given ER Diagram. [25 Marks]**

a) Number of person enrolled in course named "Database Systems"

b) List course names along with the group_id of their study groups

c) Create an index on book author

d) List person along with the departments there are chairs of

e) Create a dynamic view to show person along with the number of books borrowed


![ER Diagram showing entities: person, book, department, course, study group, room, and relationships: advises, borrows, chairs, majors in, enrolled, studies in, meets in](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
erDiagram
    PERSON ||--o{ BOOK: "borrows"
    PERSON ||--o{ COURSE: "enrolled"
    PERSON ||--o{ STUDY_GROUP: "studies in"
    PERSON ||--o{ DEPARTMENT: "majors in"
    PERSON ||--o{ DEPARTMENT: "chairs"
    PERSON ||--o{ PERSON: "advises"
    DEPARTMENT ||--o{ COURSE: "offers"
    COURSE ||--o{ ROOM: "meets in"
    STUDY_GROUP ||--o{ COURSE: "studies in"

    PERSON {
        id
        name
    }

    BOOK {
        isbn
        title
        author
    }

    DEPARTMENT {
        name
        office
    }

    COURSE {
        name
        start time
        end time
        credit status
    }

    STUDY_GROUP {
        group-id
        time
        location
    }

    ROOM {
        name
        capacity
    }

    "advises" {
        advisor
        advisee
    }

    "chairs" {
        1
    }

    "majors in" {
        1
    }

    "enrolled" {
        1
    }

    "studies in" {
        1
    }

    "meets in" {
        1
    }
```

- The diagram uses standard ER notation: rectangles for entities, ovals for attributes, diamonds for relationships.
- Cardinalities are shown on relationship lines (e.g., 1-to-many, many-to-many).
- The "advises" relationship is labeled with roles: advisor and advisee.

</details>


**Question 7: Define Normalization. What level is the given ERD normalized. Why is normalization beyond 3rd normal form not often required. [20 Marks]**

<!-- page 2 -->

**Program:** BCS  
**Semester:** Spring-2016  
**Time Allowed:** 1:00 hour  
**Course:** Database Systems (CS203)  
**Examination:** Sessional-II  
**Total Marks:** 45  
**Weightage:** 15%  
**Date:** 1st April 2016  
**Instructor:** M. Taimoor khan  

---

**NOTE:** Attempt all questions.

---

## NO ANSWER SHEET REQUIRED

---

### Scenario:

Examination system requires one question paper for each course. Course has a CrCode, Title, creditHrs and Pre-req. The pre-req of a course is another course where some courses may have none re-req while others may have many. A question paper for a course has different questions. A question has a title and marks allocated for it. A question belongs to one question paper only. Question paper has total marks as sum of marks allocated for individual questions. Exam for one or more papers is conducted in a hall. There many halls each having floor and hall number. Exam in a hall is scheduled at a specific date and time. Multiple faculty members invigilate in a hall.

---

### Question 1: Draw ERD (with cardinalities) for the given scenario. [10 Marks]

---

*(End of Page)*

<!-- page 3 -->


![ERD diagram showing entities 'employee' with attributes empID, name, rank, salary, and 'project' with attributes projID, budget, type, startDate, connected by a relationship 'worksOn' with attribute joinedOn](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
erDiagram
    employee ||--o{ worksOn: "worksOn"
    project ||--o{ worksOn: "worksOn"
    worksOn {
        date joinedOn
    }
    employee {
        int empID PK
        string name
        string rank
        int salary
    }
    project {
        int projID PK
        string type
        date startDate
        int budget
    }
```

- The relationship `worksOn` is a many-to-many relationship between `employee` and `project`.
- The attribute `joinedOn` is attached to the relationship `worksOn`, indicating when an employee joined a project.
- Primary keys (`empID`, `projID`) are underlined in the diagram and marked as `PK` in the Mermaid syntax.

</details>


Question 4: List all Super keys and Candidate keys for entity employee in given ERD [5 Marks]

Answer:

Super Keys: empID, empID→rank, empID→salary, empID→name, empID→rank→salary→name

Candidate Keys: empID

Question 5: Write relational algebra for the following scenarios by using the above diagram. [15 Marks]

i) List of employee name, rank and project startDate for projects having budget above 100000.

Query: R1 = employee ⋈ project  
R2 = π name, rank, startDate, budget (R1)  
R3 = σ budget > 100000 (R2)  
Result = π name, rank, startDate (R3)

ii) List of employees who are not working on any project.

Query: R1 = employee ⋈ project  
R2 = σ ProjectID = NULL (R1)  
Result = π empID, name, rank, salary (R2)

iii) List projects on which employee with empID 15 is working

Query: R1 = employee ⋈ project  
R2 = σ empID = 15 (R1)  
Result = π projID, type, startDate, budget (R2)

Database Systems

<!-- page 4 -->


![Handwritten rough work including two tables labeled "Name, Salary, EmpID, PH#" and "ProjID, budget, type, Start Date", and a relation expression "EmpID → bank, Salary, Name" with "R1 = employee ⋈ Project" partially written](assets/fig_p04_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Employee Table: Name, Salary, EmpID, PH#] --> B[EmpID → bank, Salary, Name]
    C[Project Table: ProjID, budget, type, Start Date] --> D[R1 = employee ⋈ Project]
```

- The diagram shows two tables: "Employee" with attributes Name, Salary, EmpID, PH#, and "Project" with attributes ProjID, budget, type, Start Date.
- A functional dependency is noted: EmpID determines bank, Salary, and Name.
- A relational join operation is partially written: R1 = employee ⋈ Project, indicating a join between the two tables.
- The diagram is hand-drawn and incomplete, with some elements crossed out or partially erased.

</details>


Question 2: What are the total numbers of Unary, Binary and Ternary relations in the above ERD. [10 Marks]  
Answer:  
Unary Relations: 1  
Binary Relations: 6  
Ternary Relations: 0  

Question 3: If we have two relations having faculty members from the table faculty where one relation represents faculty teaching courses and the other represents the faculty invigilating in exams. Are they union compatible and Why? [5 Marks]  
Answer: Yes, the union of two tables will be possible because rest of the attributes in faculty table (if exist) will be same and the datatype of the two columns faculty in invigilating and teaching courses is also same.

Database Systems
