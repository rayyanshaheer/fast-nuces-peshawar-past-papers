# sessional-1

Database Systems (CS 15)  
Sessional-1 (20 Feb, 2017)  
Instructor: Shoaib M. Khan  
**Attempt all Questions**

---

(18 points) Answer the following questions briefly.

(a) What is data Model and why are data Model needed?  

(b) Differentiate between logical and physical data independence.  

(c) Differentiate between candidate key and primary key with the help of example.  

(d) Explain the three level of architecture of ANSI/SPARC.  

(e) Explain the uniqueness and minimality of Candidate keys.  

(f) Explain the self join with the help of example.

---

(22 points) Consider the following database:

| Artist table          | Completion table         | Painting table           |
|-----------------------|--------------------------|--------------------------|
| artist_id | firstname | lastname | artist_id | painting_id | completed_year | painting_id | title                  |
| A1001     | Vincent   | Van Gogh | A1001     | P1001       | 1888           | P1001       | Cafe Terrace at Night  |
| A2002     | Claude    | Monet    | A2002     | P2002       | 1872           | P2002       | Impression, Sunrise    |
| A3003     | Edouard   | Manet    | A3003     | P3003       | 1863           | P3003       | The Luncheon on the Grass |

where primary keys are underlined. artist_id and painting_id in the Completion table are foreign keys referring to the artist and painting table respectively.

(a) If the following operations are taken, check if domain constraints, key constraints, entity integrity, or referential integrity is violated. If there is any violation, explain it.

i. Insert (A4001, Pablo, Picasso) into the Artist table.  
ii. Remove the row with the artist name 'Claude Monet' from the Artist table.  
iii. Change the value of completed_year from 1888 to 'one thousand and eight hundred and eighty-eight' in the Completion table.  
iv. Change the value of artist_id from A3003 to A5005 in the Artist table.

(b) (14 points) Use SQL to answer the following questions based on the above database:

i. (3 points) Create the Artist table and set artist_id as the primary key.  
ii. (2 points) Insert (A6006, 'Pierre-auguste', 'Renoir') into the Artist table.  
iii. (3 points) Update the Artist table and change the value of name from 'Edouard Manet' to 'Alfred Sisley'.  
iv. (3 points) List all paintings by Vincent Van Gogh.  
v. (3 points) Delete all paintings completed in 2007.

<!-- page 2 -->

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** [HANDWRITTEN]  
**Program:** BS (CS)  
**Semester:** Spring – 2019  
**Time Allowed:** 1:00 hour  
**Course:** Database Systems  

**Examination:** Sessional-I  
**Total Marks:** 33 **Weightage:** 15  
**Date:** 27 February, 2019  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## Short Questions (15 marks)

a) Why we switch from File Processing Systems to Database Systems?  
b) How we choose candidate keys.  
c) Differentiate between Entity integrity and Referential integrity.  
d) Explain how the cascade policy maintains foreign-key constraints.  
e) Explain self join with the help of example.

---

## Relational Algebra and SQL (18 marks)

Consider the following schema:  
**Student**(UIN, Name, Age)  
**Course**(CRN, CourseName, Credit)  
**Take**(UIN, CRN)

Write the relational Algebra and SQL statements for the following queries.

i. Find the Names of students who take the course with CourseName 'CS411'.  
ii. Find the UIN of students who don’t take any course with credit less than 4.  
iii. Find the Name of students whose ages are greater than 18 or who take at least one 4 credit course.

---

Database Systems
