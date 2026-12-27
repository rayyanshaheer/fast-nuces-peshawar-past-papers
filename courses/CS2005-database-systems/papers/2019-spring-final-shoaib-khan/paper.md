# final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Spring – 2019  
**Time Allowed:** 3:00 hour  
**Course:** Database Systems  

**Examination:** Final  
**Total Marks:** 50  
**Weightage:** 50  
**Date:** 24 May, 2019  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1. Based on the current tuples in the following table, find all candidate keys of the table. (6 pts)

| A   | B   | C   | D   | E   |
|-----|-----|-----|-----|-----|
| $a_1$ | $b_1$ | $c_1$ | $d_1$ | $e_4$ |
| $a_1$ | $b_1$ | $c_2$ | $d_2$ | $e_3$ |
| $a_1$ | $b_2$ | $c_3$ | $d_1$ | $e_1$ |
| $a_1$ | $b_2$ | $c_4$ | $d_2$ | $e_2$ |

---

## 2. Use Oracle Data Definition Language to create the following three tables: (6 pts)

- **Doctors**(Dr id, Name, Specialty, Telephone, Years of experience)  
- **Patients**(Patient id, Name, Sex, Address, Age, Doctor id)  
- **Records**(Dr id, Patient id, Date, Diagnosis)  

The primary key of each table is underlined. The Doctor id in the Patients table is used to indicate the primary physician of a patient. Each tuple in the Record table indicates that a doctor has seen a patient on the given date. Choose an appropriate data type for each attribute. Define appropriate foreign keys.

---

## 3. Consider the tables in Problem 2. For each question below, write a relational algebra expression AND an SQL query. (10 pts)

**(a)** Find the name of each doctor as well as the names of the doctor’s patients who are over 60.

**(b)** Find the names of those male patients who have not seen a doctor.

<!-- page 2 -->

4. Normalize the following form: (10 pts)

| Course Code | 23 | Department | Business |
|-------------|----|------------|----------|
| Course Title | Business Accounting | Tutor | Trevor Allright |
| Level | 3 | Dept Head | Mr Alan Parkes |
| Mode of Attendance | Part Time | | |
| Course Fee | £55.00 | | |
| Start Date | 29/08/2016 | | |
| End Date | 24/08/2016 | | |

| Student ID Num. | Student Name | Student Address | Student Telephone | Student DOB | Enrolment Date | Enrolled By: |
|------------------|--------------|------------------|-------------------|-------------|----------------|--------------|
| 14111 | Alan Briggs | 24 Abbey Park, Bangor, BT19 1RT | 028 91462665 07798754623 | 10/02/94 | 10/06/16 | Andrea Gilchrist |
| 14332 | Susan McBride | 19 Belmont Road, Bangor, BT19 3TR | 028 91488930 07891454235 | 01/03/95 | 03/07/16 | David Smythe |
| 14378 | David Adair | 14 Orange Park, Bangor, BT19 4TF | 028 91584630 07891834277 | 06/11/87 | 05/07/16 | Andrea Gilchrist |

5. (10 pts)  
Your task is to design a database for a banking system, which maintains information about customers and their accounts.

(a) Draw an ER diagram to model the application with the following assumptions:

- Each customer has a name, a permanent address, and a social security number.
- Each customer can have multiple phone numbers, and the same phone number may be shared by multiple customers.
- A customer can own multiple accounts, but each account is owned by a single customer.
- Each account has an account number, a type (such as saving, checking, etc.), and a balance.
- The bank issues an account statement for each account and mails it to its account owner every month. As time goes on, there will be multiple statements of the same account.
- Each statement has an issued date and a statement ID. All the statements of the same account have different statement IDs, but two different accounts could have statements with the same statement ID. For example, it is possible that account A has a statement with ID '123', while account B has another statement with the same ID '123'.

6. Show secondary index for Key field staffNo and non-key field sex. (6 pts)

| staffNo | fName | lName | position | sex | DOB | salary | branchNo |
|---------|-------|-------|----------|-----|-----|--------|----------|
| SL21 | John | White | Manager | M | 1-Oct-45 | 30000 | B005 |
| SG37 | Ann | Beech | Assistant | F | 10-Nov-60 | 12000 | B003 |
| SG14 | David | Ford | Supervisor | M | 24-Mar-58 | 18000 | B003 |
| SA9 | Mary | Howe | Assistant | F | 19-Feb-70 | 9000 | B007 |
| SG5 | Susan | Brand | Manager | F | 3-Jun-40 | 24000 | B003 |
| SL41 | Julie | Lee | Assistant | F | 13-Jun-65 | 9600 | B005 |

Database Systems

<!-- page 3 -->

7. Show bitmap index for position in the table given in Problem 6. (3 pts)

8. (6 pts)

Consider the following relations:

Movie(Title, Year, Rating, StudioName)  
Studio(Name, Country, Address)

Assume each movie is produced by just one studio, whose name is mentioned in the StudioName attribute of the Movie relation. Also, Title and Name are primary keys for Movie and Studio, respectively. The rating of a movie shows how good the movie is, and its range is [1,...,10]. The following statistics are available about the relations:

| Movie | Studio |
|-------|--------|
| T(Movie) = 24000 | T(Studio) = 1000 |
| V(Movie.StudioName) = 800 | V(Movie.Rating) = 10 |

T means Total # of records  
V means distinct values

The following query returns the movies with a rating of 10 produced in each country after 1990:

```sql
SELECT Country, Title
FROM Movie, Studio
WHERE Movie.StudioName = Studio.Name and Year > 1990 and Rating = 10
```

Suggest an optimized logical query plan for the above query. Then, estimate the size of each intermediate relation in your query plan. By intermediate relation we mean the relation created after each selection or join.

9. When you book a flight on some airlines’ web sites, you are shown a plan of the plane and asked to choose a seat. Once you have chosen the seat, you pass through a number of other screens before your purchase is completed. This process can take several minutes and you can abort the process at any time. (6 pts)

1. Describe what is meant by ‘concurrency’ in terms of the database behind this booking system.

2. Describe one problem that this concurrency could cause when customers are choosing their seat.

3. A transaction must be atomic, consistent, independent and durable. Describe what each of these four terms mean. What is the smallest transaction that satisfies these criteria in the airline example given here?

Database Systems
