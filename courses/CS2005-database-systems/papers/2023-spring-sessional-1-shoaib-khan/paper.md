# 2023-spring

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:**  
**Program:** BS (CS)  
**Semester:** Spring – 2023  
**Time Allowed:** 1:00 hour  
**Course:** Database Systems  
**Examination:** Sessional-I  
**Total Marks:** 54  
**Weightage:** 15  
**Date:** March 13, 2023  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1.  
**CLO 2 (marks 20)**

a) List and give an example of the three types of binary relationship in the Entity Relationship Diagram.

b) When would result set from a LEFT OUTER JOIN have more rows than an INNER JOIN?

c) Write the SQL query to perform FULL OUTER JOIN of your two tables and show the output of the joining, also write the relational algebra of the query.

d) Discuss the entity integrity and referential integrity constraints. Why is each considered important?

---

## 2.  
**CLO 4 (marks 10)**

Consider the following relations for a database that keeps track of student’s enrolments in courses and the books adopted for each course:

- STUDENT(Reg#, Name, Major, Bdate)
- COURSE(Course#, Cname, Dept)
- ENROLL(Reg#, Course#, Quarter, Grade)
- BOOK_ADOPTION(Course#, Quarter, Book_isbn)
- TEXT(Book_isbn, Book_title, Publisher, Author)

Specify the foreign keys for this database also write the queries for creating the tables.

---

## 3.  
**CLO 5 (marks 24)**

Write the SQL for the following queries on the COMPANY relational database shown below.

a) Retrieve the names of all employees in department 5 who work more than 10 hours per week on the ProductX project.

b) List the names of all employees who have a dependent with the same first name as themselves.

c) Find the names of all employees who are directly supervised by ‘Franklin Wong’.

d) For each project, list the project name and the total hours per week (by all employees) spent.

---

Database Systems

<!-- page 2 -->

on that project.

e) Retrieve the names of all employees who work on every project.

f) Retrieve the names of all employees who do not work on any project.

g) For each department, retrieve the department name and the average salary of all employees working in that department.

h) Retrieve the average salary of all female employees.

| Fname | Minit | Lname | Ssn | Bdate | Address | Sex | Salary | Super_ssn | Dno |
|-------|-------|-------|-----|-------|---------|-----|--------|-----------|-----|
| John | B | Smith | 123456789 | 1965-01-09 | 731 Fondren, Houston, TX | M | 30000 | 333445555 | 5 |
| Franklin | T | Wong | 333445555 | 1955-12-08 | 638 Voss, Houston, TX | M | 40000 | 888665555 | 5 |
| Alice | J | Zelaya | 999887777 | 1989-01-19 | 3321 Castle, Spring, TX | F | 25000 | 987654321 | 4 |
| Jennifer | S | Wallace | 987654321 | 1941-06-20 | 291 Berry, Bellaire, TX | F | 43000 | 888665555 | 4 |
| Ramesh | K | Narayan | 666884444 | 1962-09-15 | 675 Fire Oak, Humble, TX | M | 38000 | 333445555 | 5 |
| Joyce | A | English | 453453453 | 1972-07-31 | 5631 Rice, Houston, TX | F | 25000 | 333445555 | 5 |
| Ahmad | V | Jabbar | 987987687 | 1969-03-29 | 980 Dallas, Houston, TX | M | 25000 | 987654321 | 4 |
| James | E | Borg | 888665555 | 1937-11-10 | 450 Stone, Houston, TX | M | 55000 | NULL | 1 |

| Dname | Dnumber | Mgr_ssn | Mgr_start_date |
|-------|---------|---------|----------------|
| Research | 5 | 333445555 | 1988-05-22 |
| Administration | 4 | 987654321 | 1995-01-01 |
| Headquarters | 1 | 888665555 | 1981-06-19 |

| Dnumber | Dlocation |
|---------|-----------|
| 1 | Houston |
| 4 | Stafford |
| 5 | Bellaire |
| 5 | Sugarland |
| 5 | Houston |

| Essn | Pno | Hours |
|------|-----|-------|
| 123456789 | 1 | 32.5 |
| 123456789 | 2 | 7.5 |
| 666884444 | 3 | 40.0 |
| 453453453 | 1 | 20.0 |
| 453453453 | 2 | 20.0 |
| 333445555 | 2 | 15.0 |
| 333445555 | 3 | 10.0 |
| 333445555 | 10 | 10.0 |
| 333445555 | 20 | 10.0 |
| 999887777 | 20 | 30.0 |
| 999887777 | 10 | 10.0 |
| 987987687 | 10 | 35.0 |
| 987987687 | 30 | 5.0 |
| 987654321 | 30 | 20.0 |
| 987654321 | 20 | 15.0 |
| 888665555 | 20 | NULL |

| Pname | Pnumber | Plocation | Dnum |
|-------|---------|-----------|------|
| ProductX | 1 | Bellaire | 5 |
| ProductY | 2 | Sugarland | 5 |
| ProductZ | 3 | Houston | 5 |
| Computerization | 10 | Stafford | 4 |
| Reorganization | 20 | Houston | 1 |
| Newbenefits | 30 | Stafford | 4 |

| Essn | Dependent_name | Sex | Bdate | Relationship |
|------|----------------|-----|-------|--------------|
| 333445555 | Alice | F | 1986-04-05 | Daughter |
| 333445555 | Theodora | M | 1983-10-25 | Son |
| 333445555 | Joy | F | 1958-05-03 | Spouse |
| 987654321 | Abner | M | 1942-02-28 | Spouse |
| 123456789 | Michael | M | 1988-01-04 | Son |
| 123456789 | Alice | F | 1988-12-30 | Daughter |
| 123456789 | Elizabeth | F | 1967-09-00 | Spouse |

database Systems
