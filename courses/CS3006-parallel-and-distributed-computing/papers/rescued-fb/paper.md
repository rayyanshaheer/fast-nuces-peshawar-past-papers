# rescued-fb

National University of Computer and Emerging Sciences  
Peshawar Campus  

CLO 3: Perform analytical modelling, dependence, and performance analysis of parallel algorithms and programs  

| Question A | 2*10= 20 Marks | Estimated time 30 Min |  
|------------|----------------|------------------------|  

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

i.  Draw the complete task dependency graph required to obtain F(5). Consider the program don't use memorization, so repeated calls to a function represent separate execution. [4]  
ii. Identify the independent tasks that can execute concurrently. [2]  
iii. Calculate the total amount of work, the critical path and maximum theoretical parallelism if every leaf computation takes one unit of time. [4]  

**B.** A university's student-result processing system takes 480 milliseconds to complete on a single CPU core. Profiling shows that a maximum of 88% of the program can be parallelized. However, due to synchronization and communication overhead, only 80% of the parallel portion actually benefits from multiple cores.  

i.  Determine the effective serial portion and effective parallel portion of the program. [4]  
ii. Calculate the parallel execution time when the program is executed on 8 CPU cores. Assume the effective parallel portion is distributed evenly among the available cores. [3]  
iii. Calculate the speedup achieved using 8 CPU cores compared with a single core. [3]  

Department of Computer Science
