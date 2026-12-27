# 2022

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS & SE  
**Semester:** Spring-2022  
**Time Allowed:** 02 hours 40 minutes  
**Course:** Database Systems Lab  
**Date:** 7th June, 2022  

**Examination:** Final  
**Total Marks:** 60  
**Weightage:** 45  
**Instructor:** Muhammad Usman  
**Paper Type:** EVEN  

---

## NOTE:
- Attempt all questions.
- Don’t rush, carefully understand the problem and then go for solution.
- Understanding the question is the part of Exam.
- An individual may be assigned a straight-forward 0 if the submitted assessed task is copied/cheated from another individual/internet/found using internet.
- Create a folder named as Paper Type followed by your Roll number, name and section (EVEN_21P-8721_Zain_4B), copy all the files (Q1.sql,Q2.sql), in that folder and submit the folder.
- Your queries should be correct with respect to the design of this dataset. In other words, we should be able to use your SQL queries on another dataset with the same schema and get correct answers even if the actual data within is different.

---

## Question # 01  
**(48 Marks) 3 per query**

Run the script named hr.sql (provided) and you will get a database named hr with the following tables as shown in below figure 1.



```text
[Note: The figure referenced (Figure 1) is not visible in the provided image. The text mentions it, but no diagram is present on this page.]
```

```text
[End of Page 1]
```

<!-- page 2 -->


![hr schema diagram showing tables REGION, COUNTRIES, LOCATIONS, DEPARTMENTS, JOBS, EMPLOYEES, JOB_HISTORY with their attributes and relationships](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
erDiagram
    REGIONS ||--o{ COUNTRIES: REGION_ID
    COUNTRIES ||--o{ LOCATIONS: COUNTRY_ID
    LOCATIONS ||--o{ DEPARTMENTS: LOCATION_ID
    DEPARTMENTS ||--o{ EMPLOYEES: DEPARTMENT_ID
    JOBS ||--o{ EMPLOYEES: JOB_ID
    EMPLOYEES }o--|| EMPLOYEES: MANAGER_ID
    EMPLOYEES ||--o{ JOB_HISTORY: EMPLOYEE_ID
    JOBS ||--o{ JOB_HISTORY: JOB_ID
    DEPARTMENTS ||--o{ JOB_HISTORY: DEPARTMENT_ID

    REGIONS {
        REGION_ID int PK
        REGION_NAME varchar
    }

    COUNTRIES {
        COUNTRY_ID char PK
        COUNTRY_NAME varchar
        REGION_ID int
    }

    LOCATIONS {
        LOCATION_ID int PK
        STREET_ADDRESS varchar
        POSTAL_CODE varchar
        CITY varchar
        STATE_PROVINCE varchar
        COUNTRY_ID char
    }

    DEPARTMENTS {
        DEPARTMENT_ID int PK
        DEPARTMENT_NAME varchar
        MANAGER_ID int
        LOCATION_ID int
    }

    JOBS {
        JOB_ID varchar PK
        JOB_TITLE varchar
        MIN_SALARY decimal
        MAX_SALARY decimal
    }

    EMPLOYEES {
        EMPLOYEE_ID int PK
        FIRST_NAME varchar
        LAST_NAME varchar
        EMAIL varchar
        PHONE_NUMBER varchar
        HIRE_DATE date
        JOB_ID varchar
        SALARY decimal
        COMMISSION_PCT decimal
        MANAGER_ID int
        DEPARTMENT_ID int
    }

    JOB_HISTORY {
        EMPLOYEE_ID int PK
        START_DATE date PK
        END_DATE date
        JOB_ID varchar
        DEPARTMENT_ID int
    }
```

- The diagram represents a relational database schema for an HR system with 7 tables and their relationships.
- All primary keys are marked with `PK` and foreign keys are shown via directed lines from referencing to referenced tables.
- Self-referencing relationship in EMPLOYEES (MANAGER_ID → EMPLOYEE_ID) indicates hierarchical reporting structure.

</details>


Figure 1: hr schema

Design SQL queries that answer the questions listed below (one query per question).

1. Display the names of clerks who earn a salary more than the lowest salary of any programmer.

2. Display the names of employees who earn a salary more than that of Peter or that of salary greater than that of Lisa.

3. Show the data of departments table as :

The department whose id is (department_id) is in (location_id) and its name is (department_name).

Example:
The department whose id is 10 is in 1700 and its name is Administration
The department whose id is 20 is in 1800 and its name is Marketing
The department whose id is 30 is in 1700 and its name is Purchasing

4. Display the employee(s) earning the third highest salary.

5. Display the employee names who are working in Toronto.

6. Display the names of the employees who earn highest salaries in their respective job groups.

7. Display the employee names who are working in Finance department.

<!-- page 3 -->

Write a query that would display the employee name, job where each employee works and the name of their dept.

Write a query which generates a list of location passwords, using the last three digits of postal code, first two characters of city and length of street address. Label the column as Location_Password.

10. Display department names and employee count for those departments having no more than 2 employees.

11. Display for all employees, their name, their job title, their department name, the city they are located in, the country name and the region.

12. What is the minimum salaries grouped by department id for those groups having a minimum salary less than 5000. Listed by the minimum salary.

13. Write a query to display the name and job title of all employees working in dept 20.

14. Create a View (virtual table) that Display the employee number and name for employee working as clerk and earning highest salary among clerks.

15. Write a query to list the employees in dept 20 with the same job as anyone in dept 50.

16. Issue a query to list all the employees who salary is > the average salary of their own dept.

Question # 02

1. Create a single stored procedure for the regions and countries table to insert data. The stored procedure must take values as parameters.
[5 Marks]

2. Consider the following table person.
[7 Marks]
Table: Person

+----------------+----------+

| Column Name    | Type     |

+----------------+----------+

| id             | int      |
| --- | --- |
| email          | varchar  |

+----------------+----------+

id is the primary key column for this table. Each row of this table contains an email.

<!-- page 4 -->

Write an SQL query to delete all the duplicate emails, keeping only one unique email with the smallest id. Note that you are supposed to write a DELETE statement and not a SELECT one.

The query result format is in the following example.

**Example:**

**Input:**

Person table:

```text
+----+------------------+
| id | email            |
+----+------------------+
| 1  | john@example.com |
| 2  | bob@example.com  |
| 3  | john@example.com |
+----+------------------+
```

**Output:**

```text
+----+------------------+
| id | email            |
+----+------------------+
| 1  | john@example.com |
| 2  | bob@example.com  |
+----+------------------+
```

Explanation: john@example.com is repeated two times. We keep the row with the smallest Id = 1.
