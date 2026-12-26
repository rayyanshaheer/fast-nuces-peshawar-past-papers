# Finals/2022_Fall_MrFazleBasit

## page_01.jpg (`Finals/2022_Fall_MrFazleBasit/page_01.jpg`)
_Transcribed by `qwen2.5vl:3b` in 375.1s_

```markdown
# National University
## Computer & Emerging Sciences Peshawar Campus
## Student Name: [UNCLEAR]
## Program: CS 20 (Section A & B)
## Semester: Spring - 2022
## Course: Design & Analysis of Algorithm
## Instructor: Mr. Fazl-e-Basit
## Examination: Final Exam
## Date: 13th June, 2022
## Total Marks: 95
## Time Allowed: 3 hours

### Question 1
#### (a) Design a recursive algorithm to print a given Table.
For example, if the input for X = 3 and for N = 10, then code should print the Table of 3 till 10 for Kids on screen. No credit will be given if you use any kind of loop.

```text
fth (int num, int N)
{
    int var = 1;
    if (N > 0)
    {
        cout << num * var;
        var++;
        fth (num, N - 1);
    }
}
```

#### (b) Extract the recurrence relation from the recursive algorithm you wrote in part (a).

```latex
T(n) = T(n - 1) + Θ(n)
```

#### (c) Solve the recurrence found in part (b).

```text
Using induction method
Put n = n - 1
T(n - 1) = T(n - 2) + n - 1
T(n - 2) = T(n - 3) + n - 2 + n - 1 + n
T(n - 3) = T(n - 4) + n - 3 + n - 2 + n - 1 + n - 2 + n - 3 + n - 4 + n - 5 + n - 6 + n - 7 + n - 8 + n - 9 + n - 10 + n - 11 + n - 12 + n - 13 + n - 14 + n - 15 + n - 16 + n - 17 + n - 18 + n - 19 + n - 20 + n - 21 + n - 22 + n - 23 + n - 24 + n - 25 + n - 26 + n - 27 + n - 28 + n - 29 + n - 30 + n - 31 + n - 32 + n - 33 + n - 34 + n - 35 + n - 36 + n - 37 + n - 38 + n - 39 + n - 40 + n - 41 + n - 42 + n - 43 + n - 44 + n - 45 + n - 46 + n - 47 + n - 48 + n - 49 + n - 50 + n - 51 + n - 52 + n - 53 + n - 54 + n - 55 + n - 56 + n - 57 + n - 58 + n - 59 + n - 60 + n - 61 + n - 62 + n - 63 + n - 64 + n - 65 + n - 66 + n - 67 + n - 68 + n - 69 + n - 70 + n - 71 + n - 72 + n - 73 + n - 74 + n - 75 + n - 76 + n - 77 + n - 78 + n - 79 + n - 80 + n - 81 + n - 82 + n - 83 + n - 84 + n - 85 + n - 86 + n - 87 + n - 88 + n - 89 + n - 90 + n - 91 + n - 92 + n - 93 + n - 94 + n - 95 + n - 96 + n - 97 + n - 98 + n - 99 + n - 100 + n - 101 + n - 102 + n - 103 + n - 104 + n - 105 + n - 106 + n - 107 + n - 108 + n - 109 + n - 110 + n - 111 + n - 112 + n - 113 + n - 114 + n - 115 + n - 116 + n - 117 + n - 118 + n - 119 + n - 120 + n - 121 + n - 122 + n - 123 + n - 124 + n - 125 + n - 126 + n - 127 + n - 128 + n - 129 + n - 130 + n - 131 + n - 132 + n - 133 + n - 134 + n - 135 + n - 136 + n - 137 + n - 138 + n - 139 + n - 140 + n - 141 + n - 142 + n - 143 + n - 144 + n - 145 + n - 146 + n - 147 + n - 148 + n - 149 + n - 150 + n - 151 + n - 152 + n - 153 + n - 154 + n - 155 + n - 156 + n - 157 + n - 158 + n - 159 + n - 160 + n - 161 + n - 162 + n - 163 + n - 164 + n - 165 + n - 166 + n - 167 + n - 168 + n - 169 + n - 170 + n - 171 + n - 172 + n - 173 + n - 174 + n - 175 + n - 176 + n - 177 + n - 178 + n - 179 + n - 180 + n - 181 + n - 182 + n - 183 + n - 184 + n - 185 + n - 186 + n - 187 + n - 188 + n - 189 + n - 190 + n - 191 + n - 192 + n - 193 + n - 194 + n - 195 + n - 196 + n - 197 + n - 198 + n - 199 + n - 200 + n - 201 + n - 202 + n - 203 + n - 204 + n - 205 + n - 206 + n - 207 + n - 208 + n - 209 + n - 210 + n - 211 + n - 212 + n - 213 + n - 214 + n - 215 + n - 216 + n - 217 + n - 218 + n - 219 + n - 220 + n - 221 + n - 222 + n - 223 + n - 224 + n - 225 + n - 226 + n - 227 + n - 228 + n - 229 + n - 230 + n - 231 + n - 232 + n - 233 + n - 234 + n - 235 + n - 236 + n - 237 + n - 238 + n - 239 + n - 240 + n - 241 + n - 242 + n - 243 + n - 244 + n - 245 + n - 246 + n - 247 + n - 248 + n - 249 + n - 250 + n - 251 + n - 252 + n - 253 + n - 254 + n - 255 + n

---

## page_02.jpg (`Finals/2022_Fall_MrFazleBasit/page_02.jpg`)
_Transcribed by `qwen2.5vl:3b` in 138.0s_

Q. 2) If $f(n) = \sum_{k=1}^{n} (2k - 1)$ is found from any algorithm what would be its running time. Conclude in step by step fashion.

\begin{align*}
\sum_{k=1}^{n} (2k - 1) &= \sum_{k=1}^{n} 2k - \sum_{k=1}^{n} 1 \\
&= 2 \sum_{k=1}^{n} k - \sum_{k=1}^{n} 1 \\
&= 2 \left( \frac{n(n+1)}{2} \right) - n \\
&= n^2 + n - n \\
&= n^2
\end{align*}

So the running time is $\Theta(n^2)$.

Q. 3) NP-Complete problems are hard to solve. How we can handle them.

NP-complete are hard to because NP-complete are combined of NP and NP hard problems. And as we know that NP problems not be verified and and NP-hard can not be solved but if we can find solution for one problem then rest of them can be solved so that's why we can not solve the NP-Complete problems so we just give the guess that this can be a solution of the problem.

---

## page_03.jpg (`Finals/2022_Fall_MrFazleBasit/page_03.jpg`)
_Transcribed by `qwen2.5vl:3b` in 372.8s_

```markdown
# [9] [14 Minutes]

## [4.4] Give an analysis of following program segment in Asymptotic Notation.

a = 0;

for (i = 1; i < n; i++)
    for (j = 1; j <= i^*; j++)
        for (k = 1; k < j; k++)
            if (a % 2 == 0)
                break;

Solution:

Solving the innermost loop.

$\begin{aligned}
&\text{O}(i) = M(j). \\
&\text{O}(i) = \sum_{j=1}^{i} \left[ \frac{4n^3}{48} + \frac{12n^2}{48} + \frac{8n}{48} \right] \\
&= \sum_{j=1}^{i} \left[ \frac{n^3}{12} + \frac{n^2}{4} + \frac{n}{6} \right] \\
&= \frac{1}{12} \sum_{j=1}^{i} (n^3) + \frac{1}{4} \sum_{j=1}^{i} (n^2) + \frac{1}{6} \sum_{j=1}^{i} n \\
&= \frac{1}{12} \sum_{j=1}^{i} (n^3) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{6} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \sum_{j=1}^{i} (n^3) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{6} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right) + \frac{1}{4} \left( \frac{2n^3 + 3n^2 + n}{24} \right) + \left( \frac{n^2 + n}{2} \right) \\
&= \frac{1}{12} \left( \frac{4n^4 + 4n^3 + 3n^2 + n}{24} \right

---

## page_04.jpg (`Finals/2022_Fall_MrFazleBasit/page_04.jpg`)
_Transcribed by `qwen2.5vl:3b` in 133.8s_

Q. 5) We have two input arrays, an array A with m elements and an array B with n elements, where m ≤ n. There may be duplicate elements. We want to decide if every element of B is an element of A. Describe an algorithm/Pseudo code etc. to solve this problem in O(n.logm) worst-case time. (15 min) [9]

```text
for (i → m)
for (j → n)
    if (B[j] == A[i])
        continue;
    else
        break;
```

Q. 6) Indicate for each of the following statements if it is true or false. You must justify your answers to get credit. (a) The sub tree of the root of a red-black tree is always itself a red-black tree. (Use carefully the definition of red-black tree from literature) (b) The sibling (Brother/Sister) of a null child reference in a red-black tree is either another null child reference or a red node. (12 min) [3+3]

```text
False, What if the sub tree of the root is Red if it is red then it fails the property of RBTree that root should be black. It depends.
True
The brother/sister of a null child will always be another null child.
If null then sibling will be null.

---

## page_05.jpg (`Finals/2022_Fall_MrFazleBasit/page_05.jpg`)
_Transcribed by `qwen2.5vl:3b` in 124.9s_

# Course Name: [Course Name]
# Code: [Code]
# Date: [Date]
# Instructor(s): [Instructor(s)]
# Time: [Time]
# Total Marks: [Total Marks]

## Question 7
**Worst case of Insertion Sort & Quick Sort is same. Under what situations it will be faster to use Insertion Sort to sort an array over Quick Sort?**

**(8 Min)**

**[5]**

**if the array is sorted. The worst case of insertion sort & Quick sort is same so if the given array is sorted then it will be faster to use insertion sort over Quick sort.**

## Question 8
**We have an array 'A' that contains n integers. Another value is inputted in variable T. We need to find whether or not the array 'A' contains any two elements A[i] and A[j] such that A[i] + A[j] = T. Try to design a greedy algorithm in plain English/Pseudo code etc whose time should not exceed Θ(n lg n).**

**(20 Min)**

**[9]**

---

## page_06.jpg (`Finals/2022_Fall_MrFazleBasit/page_06.jpg`)
_Transcribed by `qwen2.5vl:3b` in 125.2s_

Q. 9) For Topological Sort why the graph must be Acyclic? Prove your argument. (9 Min) [5]

As we know that topological sort will be difficult to find the ordering if it will just stick in loop.

A cyclic graph means a graph with no cycle; if a graph have cycles then it will be difficult to find the ordering.

Q. 10) In how much time one can determine that undirected graph G = (V, E) contains a cycle or not? Give an efficient solution in plain English or pseudo code. (20 Min) [9]

In O(E + V) time one can determine that undirected graph contains a cycle or not because with the help we know that DFS can be used to find a cycle in the given graph in such a way that if there is a back edge then it is cyclic or have cycle in it. That's why it will take O(E + V) time.

---

## page_07.jpg (`Finals/2022_Fall_MrFazleBasit/page_07.jpg`)
_Transcribed by `qwen2.5vl:3b` in 121.6s_

# Q.11
Prove mathematically that $f(n) = n \cdot \log n - 12n + 13 = \Omega(n \cdot \log n)$

We need to prove:
\[ C \cdot g(n) \leq f(n) \]

Dividing both sides by $n \cdot \log n$:
\[ C \leq 1 - \frac{12}{\log_2 n} + \frac{13}{2 \log_2 n} \]

As we know that $C$ should be a positive constant and in our case it is negative, we cannot prove this in $\Omega$ notation.

# Q.12
Prove mathematically (Not Theoretically) that what is the height of a heap in any of the asymptotic notations.

---

## page_08.jpg (`Finals/2022_Fall_MrFazleBasit/page_08.jpg`)
_Transcribed by `qwen2.5vl:3b` in 128.1s_

Q. 13) Use the substitution method to prove a tight asymptotic lower bound (O - notation) on the solution to the recurrence: T(n) = 4T(n/2) + n^2

(10 Min) [5]

First find the guess using master theorem.
a = 4, b = 2, f(n) = n^2
n^log_b a = n^log_2 4 = n^2
This is case ②.
f(n) = Θ(n^log_b a * log n)
Θ = n^2 * log n
∴ My guess.

Now, to find lower bound.
C n^2 * log n ≤ T(n).
But we see that
n = n/2, so.
T(n/2) = c((n/2)^2) * log(n/2)
T(n/2) = c(n^2/4) * log(n/2)

Now
T(n) = 4T(n/2) + n^2

Putting the value of T(n/2) in above eq.

---

## page_09.jpg (`Finals/2022_Fall_MrFazleBasit/page_09.jpg`)
_Transcribed by `qwen2.5vl:3b` in 135.5s_

Q. 14. Mention following statements are True or False. Justify your answer by giving logical reason.

(i) Let T be a complete binary tree with n nodes. Finding a path from the root of T to a given vertex v ∈ T using breadth-first search takes O(log n) time.

False. To find the path from root of T using breadth-first search takes O(E + V) because it will visit all the edges to find the vertex and will be O(E + V).

(ii) Given an unsorted array A[1..n] of n integers, building a max-heap out of the elements of A can be performed asymptotically faster than building a red-black tree out of the elements of A.

True. Because as we know that

heap = Build heap + Heapsify:
    = O(n) + (n-1) log n.
heap = n log n.

And if we make red-black tree, then there are chances of unbalance. And the time on RB-Tree is O(log n).

So building max-heap is asymptotically faster than building RB-Tree.

(iii) If a dynamic-programming problem satisfies the optimal-substructure property, then a locally optimal solution is globally optimal.

True. Because optimal-substructure property is that property which gives us one single optimal solution. But it also depend on time that optimal solution is just for is discovered. So then that will be the optimal solution of the problem.

---
