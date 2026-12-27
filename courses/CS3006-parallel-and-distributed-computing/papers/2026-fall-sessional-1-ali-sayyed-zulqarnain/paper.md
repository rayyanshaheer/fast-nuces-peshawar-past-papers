# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

CLO 3: Perform analytical modelling, dependence, and performance analysis of parallel algorithms and programs.  

| Question 3 | 10+10+10+10 = 40 Marks | Estimated time 60 Min |  
|------------|--------------------------|-------------------------|  

a. A program’s run time was measured on 1, 2, 4 and 8 processors.  

| Processors | 1   | 2   | 4   | 8   |  
|------------|-----|-----|-----|-----|  
| Time (s)   | 120 | 64  | 36  | 24  |  

i. Compute the speedup for 2, 4 and 8 processors.  
ii. Using Amdahl’s law and the 8-processor result, estimate the serial fraction f.  
iii. Using that f, predict the speedup on 16 processors and the maximum speedup possible.  

b. A loop has 12 iterations; iteration i (i = 0 to 11) takes (i + 1) ms. It runs on 3 threads. Compute the finishing time of each thread and of the loop for schedule(static), schedule(static, 1) and schedule(dynamic, 1). Compare each with the ideal time and give the efficiency.  

c. The expression y = (a + b) × (c – d) + (e × f) / (g + h) is evaluated with one task per operation. Additions and subtractions cost 1 unit; multiplications and divisions cost 3 units.  

i. Draw the task dependency graph with weights.  
ii. Find the total work, the critical path and its length, the average degree of concurrency.  

d. For each loop, state whether its iterations are independent. If not, state whether it is parallelized with OpenMP and how.  

(i)  for (i = 0; i < n; i++)     a[2*i] = a[2*i+1] + 1;  

(ii) for (i = 0; i < n-3; i++)  a[i+3] = a[i] * 2;  

(iii) for (i = 0; i < n; i++)   { x = a[i] * a[i]; b[i] = x + 1; }  

(iv) for (i = 0; i < n; i++)    s = s * a[i];  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Parallel and Distributed Computing (CS3006)**  
**Sessional-I Exam**  
Date: September 22, 2026  
Course Instructor(s): Dr. Ali Sayyed, Mr. Zulqarnain  
Total Time (Hrs): 1  
Total Marks: 40  
Total Questions: 2  


Do not write below this line.  
Attempt all the questions.  

---

**CLO 1: Demonstrate understanding of various concepts involved in parallel and distributed systems**  
**2*10 = 20 Marks**  
**Estimated time 30 Min**

---

**Question 1**

**A.** Consider a one-dimensional array computation (Assume N=16 and 4 processors):

```cpp
for (int i = 1; i < N-1; i++)
    B[i] = A[i-1] + A[i] + A[i+1];
```

i. Propose a data decomposition in which each processor receives a contiguous portion of B. [3]  
ii. Show exactly which elements of A each processor needs to access. [3]  
iii. Draw a dependency graph for the computation of B[3], B[4], B[5], B[6] [4]

**B.** Suppose pipelining is used to achieve Instruction Level Parallelism (ILP) on a CPU. The following piece of code is executed on the CPU:

```cpp
float x[1000], y[1000], z[1000];

...

for (i = 0; i < 1000; i++)
    z[i] = x[i] + y[i];
```

i. If each stage of the pipeline takes 3 milliseconds, calculate the total time required to complete all 1000 iterations of the "for" loop. [5]  
ii. Draw a pipeline execution table showing only the last seven iterations of the "for" loop. Mention which of the instructions are in the waiting, pipeline and completed stage. [5]

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

CLO 3: Perform analytical modelling, dependence, and performance analysis of parallel algorithms and programs  

| Question | 2*10= 20 Marks | Estimated time 30 Min |
|----------|----------------|------------------------|

---

**A.** Consider the following recursive computation:

```text
F(n):
    if n <= 1:
        return 1
    else
        X = F(n-1)
        Y = F(n-2)
        return X + Y
```

i.  Draw the complete task dependency graph required to obtain F(5). Consider the program don’t use memorization, so repeated calls to a function represent separate execution. [4]  
ii. Identify the independent tasks that can execute concurrently. [2]  
iii. Calculate the total amount of work, the critical path and maximum theoretical parallelism if every leaf computation takes one unit of time. [4]  

---

**B.** A university’s student-result processing system takes 480 milliseconds to complete on a single CPU core. Profiling shows that a maximum of 88% of the program can be parallelized. However, due to synchronization and communication overhead, only 80% of the parallel portion actually benefits from multiple cores.

i.  Determine the effective serial portion and effective parallel portion of the program. [4]  
ii. Calculate the parallel execution time when the program is executed on 8 CPU cores. Assume the effective parallel portion is distributed evenly among the available cores. [3]  
iii. Calculate the speedup achieved using 8 CPU cores compared with a single core. [3]  

---

Fall 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

```text
MPI_Send(b1, 2, MPI_INT, pid + 1, 0, MPI_COMM_WORLD);}
else {
    MPI_Send(b1, 2, MPI_INT, 0, 0, MPI_COMM_WORLD);}
if (pid > 0) {
    MPI_Recv(b2, 2, MPI_INT, pid - 1, 0, MPI_COMM_WORLD, &s);}
else {
    MPI_Recv(b2, 2, MPI_INT, 3, 0, MPI_COMM_WORLD, &s);}
```

The initial values of the arrays are:

| Process | P1 (pid=0) | P2 (pid=1) | P3 (pid=2) | P4 (pid=3) |
|---------|------------|------------|------------|------------|
| b1      | 4, 7       | 2, 6       | 8, 5       | 9, 3       |
| b2      | ?, ?       | ?, ?       | ?, ?       | ?, ?       |

f. A parallel computing system consists of five MPI processes (P0, P1, P2, P3, and P4). Each process maintains an integer array containing five elements. The arrays are initialized as follows:

| P0 | 10 | 20 | 30 | 40 | 50 |
|----|----|----|----|----|----|
| P1 | 60 | 70 | 80 | 90 | 100 |
| P2 | 110 | 120 | 130 | 140 | 150 |
| P3 | 160 | 170 | 180 | 190 | 200 |
| P4 | 210 | 220 | 230 | 240 | 250 |

Write an MPI function to obtain the following results on P1.

| P1 | 550 | 600 | 650 | 700 | 750 |

Fall 2026  
Department of Computer Science
