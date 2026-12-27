# 2015-spring-sessional-1-engr-mutammad-was

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS12  
**Semester:** SPRING – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Data Mining  
**Examination:** Sessional - I  
**Total Marks:** 20 **Weightage:** 15  
**Date:** Wednesday March 11, 2015  
**Instructor:** Engr. Muhammad Waqas  

---

**NOTE:** Attempt all questions.

---

## Question 1: (5 marks)

What is Data Mining? Give an example of how data mining may be used by banks.

---

## Question 2: (5 marks)

Suppose that a patient record table contains the attributes *name*, *gender*, *fever*, *cough*, *test-1*, *test-2*, *test-3*, and *test-4*, where *name* is an object identifier, *gender* is a symmetric attribute, and the remaining attributes are asymmetric binary. For asymmetric attribute values, let the values *Y*(yes) and *P*(positive) be set to 1, and the value *N*(no or negative) be set to 0. Suppose that the distance between objects (patients) is computed based only on the asymmetric attributes. Compute the dissimilarity distance between Jack & Mary.

| name  | gender | fever | cough | test-1 | test-2 | test-3 | test-4 |
|-------|--------|-------|-------|--------|--------|--------|--------|
| Jack  | M      | Y     | N     | P      | N      | N      | N      |
| Jim   | M      | Y     | Y     | N      | N      | N      | N      |
| Mary  | F      | Y     | N     | P      | N      | P      | N      |
| ...   | ...    | ...   | ...   | ...    | ...    | ...    | ...    |

---

## Question 3: (10 marks)

Consider the following 9 transactions and 5 items in the table given below. Construct a FP-Growth tree for finding the frequent item-sets.

| ID | Transactions         |
|----|----------------------|
| 1  | BOOKS, CD, VIDEO     |
| 2  | CD, GAMES            |
| 3  | CD, DVD              |
| 4  | BOOKS, CD, GAMES     |
| 5  | BOOKS, DVD           |
| 6  | CD, DVD              |
| 7  | BOOKS, DVD           |
| 8  | BOOKS, CD, DVD, VIDEO|
| 9  | BOOKS, CD, DVD       |


![Hand-drawn sketch of a partial FP-tree with nodes labeled 'C', 'D', 'V', and branching structure](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[C] --> B[D]
    B --> C[V]
    A --> D[B]
    D --> E[?]
    C --> F[?]
```

- The diagram shows a partial FP-tree with nodes labeled 'C', 'D', 'V', and 'B'.
- Node 'C' branches to both 'D' and 'B'.
- Node 'D' further branches to an unlabeled node (marked as '?').
- Node 'V' also branches to an unlabeled node (marked as '?').
- The structure suggests a prefix tree with multiple paths, typical of FP-tree construction.

</details>


---

Data Mining  

Scanned by CamScanner
