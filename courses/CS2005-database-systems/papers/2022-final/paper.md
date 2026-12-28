# 2022-final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** _________________________  

**Program:** BS (CS)  
**Semester:** Spring – 2022  
**Time Allowed:** 1:00 hour  
**Course:** Database Systems  

**Examination:** Final  
**Total Marks:** 100  
**Weightage:** 50  
**Date:** 21st June 2022  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1 ERD (20 marks)

Suppose you and your friends are starting an e-commerce company which sells various kinds of products in daily life like perfume and toys online. Now you are trying to design the company’s website. Based on the following requirements, design an ER diagram for the database of the website. For each binary relationship you identified, state the cardinalities (1:1, 1:m or m:n) on the entities participating in this relationship.

- The database maintains the information of **customers**, including the customer’s name, email address, shipping address, billing address, credit card number, and phone number. In order to arrange the shipment efficiently and reduce the cost, the shipping address is composed by street, state and zip code.

- There are two kinds of customers, **registered customer** and **non-registered customer**. Registered customers are identified by their registered ids, and for each non-registered customer, a temporary id is used.

- A **product** has a product id, a name, its price, a supplier (from where this product is purchased) and a description. Each product is identified by the product id.

- Each **product** has a number of **items**. All the items from a same product are identical in looking, however, they are different in their item ids (imagine when you go to the supermarket; although you buy two same things, they have different barcodes). In addition, each item has a producing date. The item id alone is not enough to distinguish different items from all kinds of products; instead, it must be associated with its corresponding product id.

- Each customer can order many items at a time. When he/she is making an order, the date, time, and total amount of that order will be recorded. The total amount is not stored information but calculated each time when a customer makes an order, by adding all the prices of items together.

- Each product belongs to one or more **categories**. For example, a photographer’s book can belong to both “book” and “photography”. Each category includes many kinds of products. A category has its category number, its category name, and is identified by the category number.

- For each registered customer, you will keep track of his/her favorite categories. This will be useful when you suggest products for him/her in his/her future purchase. One customer can favorite in one or more categories, and for each of his/her favorite, you will keep record of the number of purchases he/she made in this category.

<!-- page 2 -->

2 Transform ERD (15 marks)

Transform the ER model to a database schema. Identify the primary keys and foreign keys.


![ER diagram showing entities Appointment, Patient, Doctor, Clinic, Dues, Test with attributes and relationships visit, Patient dues, pat-test-at](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
erDiagram
    Patient ||--o{ Appointment: "1"
    Doctor ||--o{ Appointment: "1"
    Patient ||--o{ Dues: "1"
    Patient ||--o{ Test: "n"
    Clinic ||--o{ Test: "n"
    Appointment {
        id PK
        date
        time
        description
    }
    Patient {
        id PK
        name
        address
        sex
        DOB
        age D
    }
    Doctor {
        id PK
        name
        spetialization
        Visitinghrs D
    }
    Clinic {
        name PK
    }
    Dues {
        amount
        date D
    }
    Test {
        id PK
        description
    }

    Appointment }o--|| Patient: "n"
    Appointment }o--|| Doctor: "n"
    Patient }o--|| Dues: "n"
    Patient }o--|| Test: "n"
    Clinic }o--|| Test: "n"

    Patient ||--o{ "visit" }o--|| Doctor
    Patient ||--o{ "Patient dues" }o--|| Dues
    Patient ||--o{ "pat-test-at" }o--|| Test
    Clinic ||--o{ "pat-test-at" }o--|| Test
```

- The `PK` notation indicates primary key attributes (underlined in the diagram).
- Dashed oval `age` and `date` in `Dues` indicate derived attributes.
- Relationships are labeled with cardinalities (e.g., "1", "n") and relationship names (e.g., "visit", "Patient dues", "pat-test-at").

</details>


emp (eno, ename, bdate, title, salary, dno)  
proj (pno, pname, budget, dno)  
dept (dno, dname, mgreno)  
workson (eno, pno, resp, hours)

Queries (15 marks)

1. Write an SQL query that returns the project name, hours worked, and project number for all works on records where hours > 10.

2. Write an SQL query that returns the project name, department name, and budget for all projects with a budget < $50,000.

3. Write an SQL query that returns the employee numbers and salaries of all employees in the 'Consulting' department ordered by descending salary.

4. Write an SQL query that returns the employee name, department name, and employee title.

5. Write an SQL query that returns the employee name, project name, employee title, and hours for all works on records.

<!-- page 3 -->

# Normalization (15 marks)

A company called *FastCabs* provides a taxi service to clients. The table shown below displays some details of client bookings for taxis. Assume that a taxi driver is assigned to a single taxi, but a taxi can be assigned to one or more drivers.

a. Identify the functional dependencies that exist between the columns of the table and identify the primary key and any alternate key(s) (if present) for the table.

b. Describe why the table is not in 3NF.

c. The table is susceptible to update anomalies. Provide examples of how insertion, deletion, and modification anomalies could occur on this table.

| JobID | JobDate Time | driverID | driver Name | taxiID | clientID | clientName | jobPickUpAddress |
|-------|--------------|----------|-------------|--------|----------|------------|------------------|
| 1     | 25/07/14 10:00 | D1       | Joe Bull    | T1     | C1       | Anne Woo   | 1 Storrie Rd, Paisley |
| 2     | 29/07/14 10:00 | D1       | Joe Bull    | T1     | C1       | Anne Woo   | 1 Storrie Rd, Paisley |
| 3     | 30/07/14 11:00 | D2       | Tom Win     | T2     | C1       | Anne Woo   | 3 High Street, Paisley |
| 4     | 2/08/14 13:00  | D3       | Jim Jones   | T3     | C2       | Mark Tim   | 1A Lady Lane, Paisley |
| 5     | 2/08/14 13:00  | D4       | Steven Win  | T1     | C3       | John Seal  | 22 Red Road, Paisley |
| 6     | 25/08/14 10:00 | D2       | Tom Win     | T2     | C4       | Karen Bow  | 17 High Street, Paisley |

# B+ Tree (10 marks)

A PARTS file with Part# as the key field includes records with the following Part# values: 23, 65, 37, 60, 46, 92, 48, 71, 56, 59, 18, 21, 10, 74, 28, 15, 16, 20, 24, 28, 39. Suppose that the search field values are inserted in the given order in a B+-tree of order $p = 4$ and $p_{\text{leaf}} = 3$; show how the tree will expand and what the final tree will look like.

# Bitmap Index (10 marks)

a. Construct bitmap indexes on the attribute salary and department. Divide salary values into 4 ranges: below 50000, 50000 to below 60000, 60000 to below 70000 and above.

b. Consider a query that requests all instructors in the finance department with salary above 70000. Outline the steps in answering the query.

| ID     | Name       | Department     | Salary |
|--------|------------|----------------|--------|
| 10101  | Srinivasan | Comp. Sci.     | 65000  |
| 12121  | Wu         | Finance        | 90000  |
| 15151  | Mozart     | Music          | 40000  |
| 22222  | Einstein   | Physics        | 95000  |
| 32343  | El Said    | History        | 60000  |
| 33456  | Gold       | Physics        | 87000  |
| 45565  | Katz       | Comp. Sci.     | 75000  |
| 58583  | Califieri  | History        | 62000  |
| 76543  | Singh      | Finance        | 80000  |
| 76766  | Crick      | Biology        | 72000  |
| 83821  | Brandt     | Comp. Sci.     | 92000  |
| 98345  | Kim        | Elec. Eng.     | 80000  |

# Indexing Short Questions (15 marks)

a. What are the differences among primary, secondary, and clustering indexes? How do these differences affect the ways in which these indexes are implemented? Which of the indexes are dense, and which are not?

b. Why can we have at most one primary or clustering index on a file, but several secondary indexes?

c. How does multilevel indexing improve the efficiency of searching an index file?
