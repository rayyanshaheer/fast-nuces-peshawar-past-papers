# 2022-sessional-2

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** _________________________  
**Program:** BS (CS)  
**Semester:** Spring – 2022  
**Time Allowed:** 1:00 hour  
**Course:** Database Systems  
**Examination:** Sessional-II  
**Total Marks:** 34  
**Weightage:** 15  
**Date:** 9th May 2022  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1. The table lists sample dentist/patient appointment data. A patient is given an appointment at a specific time and date with a dentist located at a particular surgery. On each day of patient appointments, a dentist is allocated to a specific surgery for that day.

### (a) The table is susceptible to update anomalies. Provide examples of insertion, deletion, and update anomalies. (6 marks)

### (b) Identify the functional dependencies represented by the attributes. State any assumptions you make about the data and the attributes shown in this table. (6 marks)

### (c) Describe and illustrate the process of normalizing the table to 3NF relations. Identify the primary, alternate, and foreign keys in your 3NF relations. (8 marks)

| staffNo | dentistName | patNo | patName     | appointment date | appointment time | surgeryNo |
|---------|-------------|-------|-------------|------------------|------------------|-----------|
| S1011   | Tony Smith  | P100  | Gillian White | 12-Sep-13        | 10.00            | S15       |
| S1011   | Tony Smith  | P105  | Jill Bell     | 12-Sep-13        | 12.00            | S15       |
| S1021   | Helen Pearson | P108 | Ian MacKay    | 12-Sep-13        | 10.00            | S10       |
| S1024   | Helen Pearson | P108 | Ian MacKay    | 14-Sep-13        | 14.00            | S10       |
| S1032   | Robin Plevin | P105  | Jill Bell     | 14-Sep-13        | 16.30            | S15       |
| S1032   | Robin Plevin | P110  | John Walker   | 15-Sep-13        | 18.00            | S13       |

---

## 2. What are three possible approaches for mapping of binary 1:1 relationship type? Explain with examples. (6 marks)

## 3. Find the minimum number of tables required for the following ER Diagram in relational model. (8 Marks)


![ER Diagram with entities A, B, C, D and relationships R1, R2, R3, R4, with attributes a1, a2, b1, b2, c1, c2, d1, d2](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
erDiagram
    A ||--o{ R2 : "1"
    A ||--o{ R1 : "1"
    B ||--o{ R4 : "1"
    C ||--o{ R3 : "1"
    D ||--o{ R5 : "1"

    A {
        a1
        a2
    }

    B {
        b1
        b2
    }

    C {
        c1
        c2
    }

    D {
        d1
        d2
    }

    R1 ||--o{ B : "1"
    R2 ||--o{ C : "1"
    R3 ||--o{ D : "1"
    R4 ||--o{ D : "1"
    R5 ||--o{ C : "1"

    R1 {
        "1"
    }

    R2 {
        "1"
    }

    R3 {
        "1"
    }

    R4 {
        "1"
    }

    R5 {
        "1"
    }

    A }o--|| R1 : "1"
    B }o--|| R1 : "1"
    C }o--|| R2 : "1"
    C }o--|| R5 : "1"
    D }o--|| R3 : "1"
    D }o--|| R4 : "1"
```

- Entities A, B, C, D are represented as rectangles with attributes a1, a2, b1, b2, c1, c2, d1, d2 respectively.
- Relationships R1, R2, R3, R4, R5 are diamond-shaped, connecting entities with cardinality indicators (e.g., "1" on edges).
- All relationships are shown with directed lines and cardinality annotations (e.g., "1" on both ends for one-to-one, or "1" on one end and "o" on the other for one-to-many).
- The diagram includes a curved arrow near entity A, likely indicating a self-referencing relationship or a loop, but no explicit self-relationship node is labeled.

</details>


---

**Database Systems**
