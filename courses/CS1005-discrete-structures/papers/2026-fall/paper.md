# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

4. A company uses a cryptographic hash function that generates a 64-bit message digest. Before signing a document, the company computes its hash and digitally signs the resulting digest. An attacker prepares two documents:  
- Document A: An authorization to transfer Rs.10,000.  
- Document B: An authorization to transfer Rs.1,000,000.  

The attacker wants the company to sign Document A but later present Document B with the same digital signature.  

a. A security analyst claims that because the hash function is collision-resistant, two different documents cannot produce the same hash. Evaluate this claim mathematically.  

b. Assuming the hash function behaves like an ideal 64-bit hash function, estimate the number of hash computations required to find a collision using a birthday attack. Explain why the effort is significantly less than $2^{64}$.  

c. Suppose the attacker successfully constructs two documents with identical hash values. Explain how the attacker could exploit this situation to obtain a valid digital signature on Document B without the company’s private key.  

d. Would increasing the hash output from 64 bits to 256 bits eliminate the mathematical possibility of collisions? Justify your answer.  

[Time: 8 Mins, Marks: 2 + 3 + 3 + 2]  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

# National University of Computer and Emerging Sciences
## Peshawar Campus

“Photographer”) an abstract class representing a collection of common attributes and function related to all the other 3 concrete classes.

The Photographer class should contain **name** and **remuneration** (a double type value for storing *earnings*). Moreover, the functions provided by the Photographer class are **getName** (returns name of the photographer), **calRemuneration** (calculates the remuneration and stores into remuneration data-item), **getRemuneration** (returns the remuneration value), and a parameterized constructor.

The **ProductPhotographer** class (a kind of Photographer) contains the attributes **productType** (name of a product) and **nProducts** (the number of products for which the photography services was done). Moreover, the class provides its own implementation of **calRemuneration** and **getRemuneration** functions and a parameterized constructor. The remuneration of a product photographer is calculated using 3000 Rs per product.

The **ArtPhotographer** class (a kind of Photographer) contains attributes **artType** (name of the art type) and **nHours** (number of hours the photography services was provided). Moreover, the class provides its own implementation of **calRemuneration** and **getRemuneration** functions, and a parameterized constructor. The art photographer charges for his services at the rate of 1800 Rs per hour.

The **FashionPhotographer** class (a kind of ProductPhotographer and ArtPhotographer) provides its own implementation of **calRemuneration** and **getRemuneration** functions, and a parameterized constructor. The fashion photographer charges for his services using 1000 Rs per hour plus 2000 Rs per product.


![UML class diagram showing abstract class Photographer with protected attributes name and remuneration, and public methods getName, calRemuneration (pure virtual), getRemuneration (pure virtual), and constructor. ProductPhotographer and ArtPhotographer inherit from Photographer, each with their own protected attributes and public methods. FashionPhotographer inherits from both ProductPhotographer and ArtPhotographer, with its own constructor and methods. Arrows indicate inheritance relationships.](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class Photographer {
        <<abstract>>
        # string name
        # double Remuneration
        + getName()
        + calRemuneration() : =0
        + getRemuneration() : =0
        + Photographer(string)
    }

    class ArtPhotographer {
        # string artType
        # int nHours
        + calRemuneration()
        + getRemuneration()
        + ArtPhotographer(string, string, int)
    }

    class FashionPhotographer {
        + calRemuneration()
        + getRemuneration()
        + FashionPhotographer(string, string, int, string, int)
    }

    Photographer <|-- ArtPhotographer
    ArtPhotographer <|-- FashionPhotographer
```

- The diagram shows an abstract class `Photographer` with two pure virtual methods (`calRemuneration`, `getRemuneration`).
- `ArtPhotographer` inherits from `Photographer` and implements its own methods.
- `FashionPhotographer` inherits from `ArtPhotographer` (single inheritance shown), though the diagram suggests a possible multiple inheritance scenario (not fully visible).
- The `ProductPhotographer` class is partially cut off and not fully visible in the crop.

</details>


**Hint:** You need to pass the parameters accordingly # indicates protected data members, + public data member/methods and – indicates private data members.

**The sample output is**
Product Photographer: Ali, Remuneration: Rs 12000  
Art Photographer: Sara, Remuneration: Rs 9000  
Fashion Photographer: Zara, Remuneration: Rs 18000

| Question 5 | 10+10=20 Marks | Estimated time 30 Min |
|------------|----------------|------------------------|
| Part A | | |
| Complete the implementation so that the code given in the main() function works. Make sure to implement all required functions and overload the necessary operators. | | |

private:  
    int* units;

FALL 2026 Department of Computer Science Page 3 of 4

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Question 3**

a. Free vectors $\vec{A}$ and $\vec{B}$ are shown in Fig 2. Plot only graphically:  
  i. $(\vec{A} - 2\vec{B})$  
  ii. $(\vec{B} - 2\vec{A})$  

b. A car travels 35km in a direction 60° west of north first and then travels 20km due north. Plot the whole scenario graphically and compute the magnitude and direction of the car’s resultant displacement. Take angles with y-axis where they are necessary to show.

---


![x(m) vs t(s) graph with grid, labeled axes, and a piecewise linear curve from (0,0) to (2,10), then to (4,8), then to (8,-6)](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

x (m) vs t (s) graph with grid, labeled axes, and a piecewise linear curve passing through the following key coordinates:  

- (0, 0)  
- (2, 10)  
- (4, 8)  
- (5, 4)  
- (6, 0)  
- (7, -6)  
- (8, -6)  

The graph is plotted on a grid with x-axis labeled "x (m)" ranging from -6 to 10, and t-axis labeled "t (s)" ranging from 0 to 8. The curve is composed of straight-line segments connecting the above points.

</details>


Fig 1 (Question 2b)


![Coordinate system with origin O, x-axis, y-axis, vector $\vec{A}$ in first quadrant, vector $\vec{B}$ along positive y-axis](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    O[O] --> A[→A]
    O --> B[↑B]
    A & B --> x[x-axis]
    A & B --> y[y-axis]
```

- Origin labeled `O` at intersection of x and y axes.
- Vector `→A` in first quadrant, making an acute angle with positive x-axis.
- Vector `↑B` aligned with positive y-axis.
- Axes labeled `x` and `y` respectively.

</details>


Fig 2 (Question 3a)

---

The End

Fall 2026  
Department of SE

<!-- page 4 -->

# National University of Computer and Emerging Sciences
Peshawar Campus

---

**CLO #4: Apply graph models and analytical techniques to contemporary computing applications and real-world networks.**

---

## 4. A university must schedule twelve laboratory sessions, A–L, in consecutive time slots on one day. A pair of sessions sharing students or instructors cannot run simultaneously. The conflicting pairs are:

A–B, A–C, A–D, A–I, A–L,  
B–C, B–D, B–G, B–H, B–J,  
C–D, C–E, C–F, C–G, C–H, C–I, C–J, C–K,  
D–H, D–K,  
E–F,  
F–J, F–K,  
G–H,  
H–L.

**Additional university rules:**
- Sessions E and I share specialized equipment and cannot run simultaneously.
- Session C must be scheduled in the first slot.
- Session D must take place strictly before session G.
- At most three sessions may be scheduled in any one slot.
- The total number of slots should be minimized.

**a.** Model the sessions as a conflict graph, including the equipment restriction. State which rules are not captured by ordinary proper vertex coloring.

**b.** Determine the chromatic number of the augmented conflict graph. Give a valid coloring and prove that fewer colors are impossible.

**c.** Determine the minimum number of time slots satisfying all the rules. Construct a valid schedule and prove optimality.

**d.** A student suggests the following four-slot allocation. Identify all violated rules and explain whether any four-slot schedule can satisfy every requirement.

| Slot | Sessions         |
|------|------------------|
| 1    | C, L             |
| 2    | B, F, I          |
| 3    | A, E, H, J, K    |
| 4    | D, G             |

[Time: 20 Min, Marks: 3 + 4 + 4 + 4]

---

## 5. Residual Graphs guarantees to give you correct value of max flow, no matter how long it takes. What will be the maximum number of steps the system might take in order to find max flow of the following graph using residual graph method?


![Directed graph with nodes S, u, v, t and edges: S→u (150), S→v (100), u→t (100), u→v (5), v→t (150)](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    S -->|150| u
    S -->|100| v
    u -->|100| t
    u -->|5| v
    v -->|150| t
```

- Nodes: S (source), u, v, t (sink)
- All edges are directed with specified capacities
- The graph represents a flow network with source S and sink t

</details>


[Time: 5 Min, Marks: 7]

---

Fall 2026  
Department of Computer Science

<!-- page 5 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

CLO # 2: Apply formal logic proofs, logical reasoning to practical problems related to offered program.

---

**Q4: Use the principle of resolution to show that the hypotheses: [Marks 5]**

- “Rehan enrolls in the course”
- “If Rehan enrolls in the course, he will submit all assignments,”
- “If Rehan submits all assignments, he will pass the course,”
- “If Rehan does not pass the course, he will retake it next semester,”

imply the conclusion “Rehan will not retake the course next semester.” Show each resolution step clearly, naming the clauses resolved at each step.

---

**Note: Strictly use the propositions given below**

- p = Rehan enrolls in course.
- q = Rehan will submit assignments,
- r = Rehan will pass the course,
- s = Rehan will retake the course next semester

**Use only Modus Ponens and Modus Tollens only**

---

**Note the following three points**

1. **Modus Ponens**  
   $ p \rightarrow q $  
   $ p $  
   ————  
   $ q $

2. **Modus Tollens**  
   $ p \rightarrow q $  
   $ \neg q $  
   ————  
   $ \neg p $

3. If you are unable to proof, say that we can not proof this only using modus ponens and modus tollens

<!-- page 6 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  


![A 5x5 matrix grid with row labels 1,2,3,4 on the left and column labels 1,2,3,4,5 on top. The grid cells are empty or shaded. The first row and column are labeled 1 to 5. The matrix has 4 rows and 5 columns, with the last row (row 5) not labeled on the left. The cells are visually grayed-out or shaded, indicating no specific values are filled. The structure is a rectangular grid with no visible entries.](assets/fig_p06_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```markdown
|     | 1   | 2   | 3   | 4   | 5   |
|-----|-----|-----|-----|-----|-----|
| 1   | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 2   | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 3   | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 4   | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
```

Note: The matrix has 4 rows and 5 columns, with row labels 1–4 on the left and column labels 1–5 on top. All cells are shaded, indicating no specific values are filled. The structure is a rectangular grid with no visible entries.

</details>


**CLO #3: Apply mathematical induction and recurrence relations to model, analyze, and solve problems arising in computing and algorithmic contexts.**

---

**Q5: Find the Graph for the relation R = {(a,b) | a ∩ b = b ∩ a} defined on the set A = {{b}, {a,b}, {b,c}} (3 marks)**

<!-- page 7 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Discrete Structures (CS1005)  
Sessional-I Exam  
Date: Sep 2026  
Course Instructor(s)  
Dr. Nouman Azam  
Total Time (Hrs): 1  
Total Marks: 32  
Total Questions: 4  

Roll No  
Section  
Student Signature  

CLO #: 1: Express statements in terms of predicates, quantifiers and logical connectives.  

**Q1: Find a counterexample if possible. [Marks 12]**  

a. $\forall x \, \exists y \, (x < y < x + 1) \, x, y \in \mathbb{Z}^+$  

b. $\forall x \, \exists y \, (x < y < x + 2) \, x, y \in \mathbb{Z}^+$  

Note: A counterexample is a specific example that shows a statement is false. $\mathbb{Z}^+$ is the set of positive integers  

c. Find $c$ such that $\exists c \, \forall x \, (x + c = x)$ becomes true, where $c, x \in \mathbb{R}$  

d. Let $O(x,y) = x$ is older than $y$. $x, y \in$ Set of all People. What is the value of $\exists x \, \forall y \, O(x, y)$  

Note: Do not expand just tell me the final value with justification.  

**Q2: Assume that the statement “If the road is not closed and the weather is clear, then the flight will not be delayed” is in contrapositive form. [Marks 9]**  

Recover the following forms of this statement using logic expressions (not English sentences):  
a) Original implication  
b) Converse  
c) Inverse  

Note: Assume $p =$ the road is closed, $q =$ weather is clear and $r =$ flight will be delayed.  

**Q3: In a mystical village there are two kinds of inhabitants: Momins, who always speak the truth, and Hypocrites, who always lie. You meet two villagers, A and X. [Marks 6]**  

A says: “X and I are of different kinds.”  
X says: “At least two of us is a Hypocrite.” (This means either one is a Hypocrite or both of them are Hypocrites)  

Can you determine the type of A, X? Explain your reasoning, using the nature of their statements.  

Note:  
Step 1: Identification of propositions,  
Step 2: Expressions  
Step 3: Individual cases and value putting  

Spring 2025  
Department of Computer Science

<!-- page 8 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Discrete Structures (CS1005)  
Sessional-II Exam  
Date: Oct 2026  
Total Time (Hrs): 1  
Course Instructor(s)  
Dr. Nouman Azam  
Total Marks: 21  
Total Questions: 5  

Roll NO  
Section  
Student Signature  

**CLO #2: Analyze and apply properties of relations and graphs to solve problems relevant to the program.**

---

**Q1:** Consider the relation $ R = \{(a,b) \mid a - b \in \mathbb{Z}\} $ defined on set of real numbers.  
Determine the equivalence class $[3/4]$. (3 marks)

---

**Q2:** Draw Hasse Diagram for the relation given by (3 marks)  
$ R = \{(9,9), (3,3), (8,8), (1,1), (7,7), (5,5), (4,4), (9,3), (9,8), (9,1), (9,7), (9,5), (9,4), (3,5), (8,4)\} $.

---

**Q3:** Consider a relation below in matrix form (1*6 = 6 marks)

$$
M_R = 
\begin{bmatrix}
 & 1 & 3 & 4 & 5 & 7 & 8 & 9 \\
1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\
3 & 0 & 1 & 0 & 1 & 0 & 0 & 0 \\
4 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
5 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\
7 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\
8 & 0 & 0 & 1 & 0 & 0 & 1 & 0 \\
9 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\
\end{bmatrix}
$$

a) Find the minimum elements in the relation if it happens to be a partial order.  
b) Find the minimum elements in the relation if it happens to be a partial order.  
c) Find the least element in the relation if it happens to be a partial order.  
d) Find the maximum element in the relation if it happens to be a partial order  
e) For the set $\{8, 9, 4\}$ find the least upper bound  
f) For the set $\{5, 3\}$ find the greatest lower bound  

---

**Q4:** For the relation $ R = \{(1,2), (2,3), (3,4), (4,5), (1,5), (2,5), (4,2)\} $. Find matrices of the format given below for  
a) $ R^* $  
b) $ R^3 $ (6 marks)

---

Fall 2026  
Department of Computer Science
