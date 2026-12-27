# 2025-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Parallel and Distributed Computing (CS3006)  
**Final Exam**  
Date: June 2, 2025  
Course Instructor(s): Dr. Ali Sayyed  
Total Time (Hrs): 3  
Total Marks: 100  
Total Questions: 5  
Semester: SP 2025  

Student Name  
Roll No   Section   Signature  
Do not write below this line.  

Attempt all the questions.

---

## Question 1 - CLO 1:  
[20 Marks]  

a) Describe the importance of clock synchronization in distributed systems. Provide five specific reasons why it is necessary. [10 Marks]  

b) Explain the concept of task decomposition in parallel and distributed computing. Briefly describe the four task decomposition techniques with an example for each. [10 Marks]  

---

## Question 2 - CLO 1  
[20 Marks]  

a) In a distributed system, two events E1 and E2 have Lamport timestamps L(E1) = 10 and L(E2) = 12. Can we conclude that E1 happened before E2? Why or why not? [4 Marks]  

b) Explain how vector clocks solve the limitation of Lamport clocks in detecting causality. Then, construct an example where two events have different Lamport timestamps but vector clocks correctly identify them as concurrent. [6 Marks]  

c) Suppose a distributed system is sequentially consistent. Create a scenario involving at least two processes where an operation that happened later in real time appears to occur earlier in the system’s behavior. Explain why this is allowed. [8+2 Marks]  

---

## Question 3 - CLO 2  
[20 Marks]  

a) Consider the following loop  
```text
a[0] = 0;
for ( i = 1; i < n; i ++ )
    a[ i ] = a[ i -1 ] + i ;
```
There is clearly a loop-carried dependence, as the value of a[i] can’t be computed without the value of a[i -1]. Can you see a way to eliminate this dependence and parallelize the loop? [10 Marks]  

b) Synchronization is a crucial aspect of parallel programming to ensure correct execution and protected access to shared data. Explain the difference between high-level synchronization mechanisms and low-level synchronization mechanisms. Explain the difference between Barrier, Taskwait, Critical, and Atomic. Provide an example use case for each. [2+8 Marks]  

---

Department of Computer Science  
Spring 2025

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Question 4 - CLO 2**  
[20 Marks]  

a) The following code has no errors, but outputs are unpredictable. Why? How can it be fixed [5 Marks]  

```cpp
int main() {
    int x = 0;
    #pragma omp parallel
    {
        x++;
        #pragma omp barrier
        printf("x = %d\n", x);
    }
    return 0;
}
```

b) Identify the iterations executed by thread with ID 3 in the following program? [5 Marks]  

```cpp
#pragma omp parallel num_threads(4) {
    #pragma omp for schedule(static, 3)
    for (int i = 1; i <= 24; i++) {
        a[i] = i * 2;
    }
}
```

c) Write an OpenMP C/C++ program that does the following: [10 Marks]  
i. Create an array of 1,000 integers initialized with values from 1 to 1000.  
ii. Compute the sum of all elements in the array in parallel.  
iii. Use appropriate technique to avoid race conditions.  
iv. Print the final sum from the main thread only.  

---

**Question 5 - CLO 3**  
[20 Marks]  

a) Consider the following MPI code snippet and show the content of: [4 Marks]  

```cpp
int a[4] = {1, 2, 3, 4}; // array on all processes  
int b[4] = {5, 6, 7, 8}; // array on all processes  
MPI_Reduce(a, b, 4, MPI_INT, MPI_PROD, 1, MPI_COMM_WORLD);  
```

i. Array a at process 2 (if the program is run with 4 processes)  
ii. Array b at process 1 (if the program is run with 4 processes)  
iii. Array b at process 1 (if the program is run with 2 processes)  

b) Discuss the behavior and output of the following code when run with [6 Marks]  
i. 2 processes [2]  
ii. 4 processes [2]  
iii. 6 processes [2]  

```cpp
int main() {
    int data[4] = {1, 2, 3, 4}, recv;
    MPI_Init(NULL, NULL);
    int rank;
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
}
```

Spring 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

```text
MPI_Scatter(data, 1, MPI_INT, &recv, 1, MPI_INT, 0, MPI_COMM_WORLD);
printf("Rank %d got %d\n", rank, recv);
MPI_Finalize();
return 0;
}
```

c) Write an MPI program that performs the following tasks. [10 Marks]  
i. Process 1 initializes a p x p matrix where p is the number of processes in the system.  
ii. Distribute a row of the matrix to each of the process.  
iii. Each process calculates the sum of the row it receives.  
iv. Gather all the sums of the rows to Process 2.  
v. Process 2 prints the final array of row sums.
