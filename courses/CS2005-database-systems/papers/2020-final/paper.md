# 2020-final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** _________________________  
**Program:** BS (CS)  
**Semester:** Spring – 2020  
**Time Allowed:** 3:00 hour  
**Course:** Database Systems  
**Examination:** Final  
**Total Marks:** 80  
**Weightage:** 50  
**Date:** 26 June, 2020  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1. Convert the following ERD into normalize tables. (15 marks)


![Entity-Relationship Diagram showing STUDENT, COURSE, LECTURER, SUBJECTS with attributes and relationships: STUDENT has attributes STUDENT_ID, STUDENT_NAME, AGE, DOB, HOBBY, ADDRESS (with STREET, CITY, STATE, PIN), and relates to COURSE via "Attends" (M:N), to LECTURER via "Teaches" (1:M), and to SUBJECTS via "Takes" (M:N). COURSE has COURSE_ID, COURSE_NAME, and relates to SUBJECTS via "HAS" (1:M). LECTURER has LECTURER_ID, LECTURER_NAME, and relates to COURSE via "Teaches" (1:M). SUBJECTS has SUBJECT_ID, SUBJECT_NAME, and relates to COURSE via "HAS" (M:1).](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
erDiagram
    STUDENT ||--o{ COURSE: "Attends"
    STUDENT ||--o{ LECTURER: "Teaches"
    STUDENT ||--o{ SUBJECTS: "Takes"
    COURSE ||--o{ SUBJECTS: "HAS"
    LECTURER ||--o{ COURSE: "Teaches"
    LECTURER ||--o{ SUBJECTS: "Teaches"

    STUDENT {
        STUDENT_ID PK
        STUDENT_NAME
        AGE
        DOB
        HOBBY
        ADDRESS {
            DOOR#
            STREET
            CITY
            STATE
            PIN
        }
    }

    COURSE {
        COURSE_ID PK
        COURSE_NAME
    }

    LECTURER {
        LECTURER_ID PK
        LECTURER_NAME
        COURSE_ID
        SUBJECT_ID
    }

    SUBJECTS {
        SUBJECT_ID PK
        SUBJECT_NAME
        COURSE_ID
    }

    ATTENDS {
        STUDENT_ID
        COURSE_ID
    }

    TEACHES_STUDENT {
        STUDENT_ID
        LECTURER_ID
    }

    TAKES {
        STUDENT_ID
        SUBJECT_ID
    }

    HAS {
        COURSE_ID
        SUBJECT_ID
    }

    TEACHES_LECTURER {
        LECTURER_ID
        COURSE_ID
    }

    TEACHES_SUBJECT {
        LECTURER_ID
        SUBJECT_ID
    }
```

- The diagram includes composite attributes (ADDRESS) and multivalued attributes (HOBBY, AGE is dashed indicating derived).
- Relationships with cardinalities (M:N, 1:M, etc.) are represented as associative tables (e.g., ATTENDS, TAKES, etc.).
- The `SUBJECTS` entity is bolded in the original diagram, indicating emphasis or possibly a weak entity, but no identifying relationship is shown.

</details>


---

## 2. Normalize the following invoice details. (15 marks)

| Inv. no. | Date       | Customer   | Cust. no. | Address                     | Inv. Item no. | Product   | Prod no. | No. | Price  |
|----------|------------|------------|-----------|-----------------------------|---------------|-----------|----------|-----|--------|
| 123      | 01/29/2018 | John Public| 11        | 35 Wood Lane, Springfield, ME 04487 | 1             | Monitor   | 2-0023-D | 10  | $200   |
| 123      | 01/29/2018 | John Public| 11        | 35 Wood Lane, Springfield, ME 04487 | 2             | Mousepad  | 4-0023-D | 12  | 50¢    |
| 123      | 01/29/2018 | John Public| 11        | 35 Wood Lane, Springfield, ME 04487 | 3             | Chair     | 5-0023-D | 1   | $120   |
| 124      | 01/30/2018 | Jane Doe   | 12        | 72 Windy Road, Springfield, ME 04487 | 1             | Laptop    | 1-0023-D | 2   | $1,200 |
| 124      | 01/30/2018 | Jane Doe   | 12        | 72 Windy Road, Springfield, ME 04487 | 2             | Headset   | 3-0023-D | 2   | $75    |

<!-- page 2 -->

3. Consider the following table: (10 marks)

| Course | StudID | Grade |
|--------|--------|-------|
| DMS    | 2100   | 18    |
| ITP    | 2157   | 18    |
| ITP    | 2230   | 30    |
| DMS    | 2177   | 24    |
| OS     | 2340   | 30    |
| ITP    | 2200   | 23    |
| DMS    | 2157   | 28    |
| DB     | 2300   | 30    |
| DMS    | 2263   | 25    |
| DB     | 2299   | 28    |

a. Show bitmap index on Course.

b. Show secondary index on StudID.

4. Given is the following schedule over transactions $T_1, T_2, T_3$: (15 marks)

| $T_1$       | $T_2$         | $T_3$         |
|-------------|---------------|---------------|
|             | read(Z)       |               |
|             | read(Y)       |               |
|             | write(Y)      |               |
| read(X)     |               | read(Y)       |
| write(X)    |               | read(Z)       |
|             |               | write(Y)      |
|             |               | write(Z)      |
| read(Y)     | read(X)       |               |
| write(Y)    | write(X)      |               |

a. Draw the precedence graph and show that the schedule is not conflict serializable.

b. Design a concurrent schedule of $T_1, T_2$, and $T_3$ that is conflict serializable. Specify also the equivalent serial schedule.

<!-- page 3 -->

5. Consider these relations with the following properties: (10 marks)

$$  
\begin{array}{l}  
r(A, B, C) \quad \quad \quad \quad \quad \quad \quad \quad s(C, D, E) \\  
30,000 \text{ tuples} \quad \quad \quad \quad \quad \quad 60,000 \text{ tuples} \\
25 \text{ tuples fit on 1 block} \quad \quad \quad 30 \text{ tuples fit on 1 block}
\end{array}  
$$

a. Estimate the number of disk block accesses required for a natural join of r and s using a nested-loop join if r is used as the outer relation.

b. Estimate the number of disk block accesses required for a natural join of r and s using a block nested-loop join if s is used as the outer relation. Assume that there are more than 2000 memory buffers available to facilitate this operation, where each memory buffer can buffer one disk block.

6. Answer the following questions: (15 marks)

a. When and why is a multi-level index recommended?

b. When is a sparse secondary index useful?

c. Which ACID properties are ensured by the recovery system?


![A simple brown line drawing resembling a vertical bar with a horizontal base, possibly a stylized representation of a T-shape or a bracket.](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Vertical Bar] -- connects to --> B[Horizontal Base]
    style A fill:#000,stroke:#000,stroke-width:2px
    style B fill:#000,stroke:#000,stroke-width:2px
```

- The diagram represents a T-shape with a vertical bar connected to a horizontal base.
- The vertical bar is thick and extends upward from the right end of the horizontal base.
- The horizontal base is a long, thin line extending leftward from the vertical bar.

</details>
