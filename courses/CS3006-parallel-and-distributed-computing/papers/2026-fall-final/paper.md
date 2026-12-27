# 2026-fall-final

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

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

CLO 2: Implement different parallel and distributed programming paradigms and algorithms using Message-Passing Interface (MPI)/OpenMP/CUDA.  

| Question 2 | 8+8+5+10+8+5 = 40 Marks | Estimated time 80 Min |  
|------------|-----------------------------|-------------------------|  

a. Consider the following program.  
   i. Write the exact output and show how you obtained each value.  
   ii. Write the output if schedule(static) is changed to schedule(static, 1).  

```cpp
int x = 5, y = 10, z = 0;
#pragma omp parallel for num_threads(4) schedule(static) \
    firstprivate(x) lastprivate(y) reduction(+ : z)
for (int i = 0; i < 8; i++) {
    x += i;
    y = x * 2;
    z += i;
}
printf("x=%d y=%d z=%d\n", x, y, z);
```

b. A kernel is launched as k<<<1, dim3(4, 2)>>>(out) and computes:  
   i. For the thread with threadIdx = (2, 1), calculate its global index g and the value written to out[g].  
   ii. Which thread writes to out[5]? Give its threadIdx.x and threadIdx.y values.  

```cpp
int local = threadIdx.y * blockDim.x + threadIdx.x;
int g = local;
out[g] = threadIdx.y * 10 + threadIdx.x;
```

c. Write a CUDA kernel that reverses an array: out[n - 1 - i] = in[i]. Give the kernel and the launch statement for n = 10,000 with 512 threads per block, and state how many blocks and threads need to be launched.  

d. A company needs to process 100 customer records using 4 threads. Write an OpenMP C/C++ program that distributes the customer records among the threads. Each thread should initially receive a larger chunk of records, and the number of records assigned to each thread should gradually decrease as the execution progresses, with a minimum chunk size of 20 iterations. Display the thread ID, the range of iterations assigned to each thread, and the total number of iterations processed by each thread. Also, show the mathematical calculations of chunk distribution on the answer sheet, explaining how the chunk size gradually decreases for each thread and indicating which thread processes each chunk of iterations.  

e. Consider the following MPI program executed by four processes (P1, P2, P3, and P4). Each process initially holds two integer values in its local array b1, as shown in the table. Determine the final values stored in the b2 array of each process after the execution of the program. The processes execute the following MPI code  

```cpp
MPI_Status s;
if (pid < 3) {
```

Fall 2026  
Department of Computer Science
