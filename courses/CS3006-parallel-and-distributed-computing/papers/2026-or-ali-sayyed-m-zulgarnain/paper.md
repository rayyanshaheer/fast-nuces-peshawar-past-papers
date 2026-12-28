# 2026-or-ali-sayyed-m-zulgarnain

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Parallel and Distributed Computing (CS3006)  
**Sessional-I Exam**  
Date: September 22, 2026  
Course Instructor(s): Dr. Ali Sayyed, M. Zulqarnain  

Total Time (Hrs): 1  
Total Marks: 40  
Total Questions: 2  


Do not write below this line.  
Attempt all the questions.  

---

## CLO 1: Demonstrate understanding of various concepts involved in parallel and distributed systems  

| Question 1 | 2*10 = 20 Marks | Estimated time 30 Min |
|------------|------------------|------------------------|

### A. Consider a one-dimensional array computation (Assume N=16 and 4 processors):

```cpp
for (int i = 1; i < N-1; i++)
    B[i] = A[i-1] + A[i] + A[i+1];
```

i. Propose a data decomposition in which each processor receives a contiguous portion of B. [3]  
ii. Show exactly which elements of A each processor needs to access. [3]  
iii. Draw a dependency graph for the computation of B[3], B[4], B[5], B[6] [4]  

### B. Suppose pipelining is used to achieve Instruction Level Parallelism (ILP) on a CPU. The following piece of code is executed on the CPU:

```cpp
float x[1000], y[1000], z[1000];
...
for (i = 0; i < 1000; i++)
    z[i] = x[i] + y[i];
```

i. If each stage of the pipeline takes 3 milliseconds, calculate the total time required to complete all 1000 iterations of the "for" loop. [5]  
ii. Draw a pipeline execution table showing only the last seven iterations of the "for" loop. Mention which of the instructions are in the waiting, pipeline and completed stage. [5]  

---

Fall 2026  
Department of Computer Science
