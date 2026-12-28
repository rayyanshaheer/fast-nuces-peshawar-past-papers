# 2018-spring-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS17(ABC)  
**Semester:** Spring – 2018  
**Time Allowed:** 3:00 hour  
**Course:** Digital Logic Design  
**Examination:** Final  
**Total Marks:** 100  
**Weightage:** 50%  
**Date:** May 2018  
**Instructor:** Nouman Azam  

---

**NOTE:** Attempt all questions.

---

## 1. A sequential circuit with two D Flip-Flops A and B, one input X, and one output Z is specified by the following input equations. (Points 6 * 5 = 30)

$$
D_A = X', \quad D_B = X'B + XA, \quad Z = XA'
$$

**A.** Derive the state table.

**B.** Derive the state diagram (mealy).

**C.** Derive the complete state table (including don't cares) using one hot bit code.

**D.** Derive the complete state table (including don't cares) using one cold bit codes.

**E.** Derive the state table corresponding to JK flip flop from the state table derived in A.

> Hint: We will need two JK flip flops and the state table will have four additional columns.

**F.** Find equations for the flip flop inputs, i.e., $J_A, K_A, J_B$ and $K_B$.

---

## 2. You are going to design a sequential circuit. The sequential circuit has three inputs namely W, X and Y. The inputs are coming as a sequence of bit strings. Whenever we have a 1 in the input sequence of Y, it means that the sequence is restarted. In case of 0's in the input sequence of Y, the sequence is continuing. We need to detect whether the first two bits of W and the first two bits of X at the start of a new sequence are the same or not. Use the variable Z for the output. For the states, assume binary codes. Below is how the circuit should work. The successfully detected patterns at the start of the sequences are shown in bold. (Points 3 * 10 = 30)

| W | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
|---|---|---|---|---|---|---|---|---|---|
| X | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| Y | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| Z | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

**A.** Derive the state diagram (mealy) for the problem.

**B.** Derive the state table for the problem.

**C.** Derive the state table using the JK flip flops.
