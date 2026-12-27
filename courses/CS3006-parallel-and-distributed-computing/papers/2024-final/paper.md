# 2024-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Parallel and Distributed Computing (CS3006)**  
**Final Exam**  
Date: May 25, 2024  
Course Instructor(s): Dr. Ali Sayyed  
Total Time (Hrs): 3  
Total Marks: 100  
Total Questions: 5  
Semester: SP 2024  


Do not write below this line.  
Attempt all the questions.

---

## Question 1 - CLO 1: [20 Marks]

a) What is the essential difference between caching and replication? [12 minutes – 8 Marks]  
b) Lamport timestamps do not capture causality. Explain with the help of an example. [12 minutes – 8 Marks]  
c) Consider a client that attempts to synchronize its clock with that of a time server. The client sends a request, with the results shown below. How will the client adjust its clock after receiving the response? Time is given in [hr:min:sec:msec]. Processing time at the server is 4ms. [6 minutes – 4 Marks]

| Sent at (local time) | Round-trip delay | Response         |
|----------------------|------------------|------------------|
| 10:54:00:00          | 18 ms            | 10:54:00:10      |

---

## Question 2 - CLO 1: [20 Marks]

a) Explain how totally ordered multicasting can be implemented with Lamport’s logical clocks. [15 minutes – 10 Marks]  
b) Consider a group of three communicating processes using vector timestamps. If process P1 receives a message m with timestamp [3 2 4] from process P3, when will P1 deliver (accept) m if it is required to maintain causality? [15 minutes – 10 Marks]

---

## Question 3 - CLO 2: [20 Marks]

a) Rewrite the following program to be parallelized using OpenMP. [15 minutes – 10 Marks]

```cpp
int fibonacci(int n) {
    if (n <= 1)
        return n;
    return fibonacci(n - 1) + fibonacci(n - 2);
}

int main() {
    int n, i;
    printf("Enter the number of terms in the Fibonacci series: ");
    scanf("%d", &n);
}
```

---

Spring 2024  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

```cpp
printf("Fibonacci Series:\n");
for (i = 0; i < n; ++i) {
    printf("%d ", fibonacci(i));
}
return 0;
```

b) Suppose you're designing a simulation environment for a robotic exploration mission on Mars. The simulation involves the following steps (a to f). Write a C++ program using OpenMP to parallelize the simulation steps while ensuring data consistency and minimizing computation overhead. Consider the functions written in **bold** as already defined and implemented. Your task is to only call them and use them properly. [15 minutes – 10 Marks]  

a. Initialize the communication system to establish connections between the rover and the base station.  

b. Deploy sensors on the rover to collect environmental data.  

c. Collect sensors data, log the data, and **generate a map of the terrain** from the collected data.  

d. Analyze the map to identify safe paths for the rover.  

e. Save the identified safe paths for record.  

f. Navigate the rover through the terrain using the identified safe paths.  

[20 Marks]  

**Question 4 - CLO 2**  
a) Which of the iterations are executed by thread no 2 in the following program? [8 minutes – 4 Marks]  
```cpp
#pragma omp parallel num_threads(4) {
    #pragma omp for schedule(static,5)
    for (int i = 1; i <= 51; i++) {
        a[i] = i;
    }
}
```

b) Assuming two threads, write a parallel program using OpenMP to sum n numbers that are held in an array a[] where each thread computes half of the sum. The final result is to be held in a single location. Give clear comments explaining the code. [15 minutes – 8 Marks]  

c) Write an MPI program that uses MPI_Scatter to distribute an array of integers from process 0 to all processes. Each process should double the received values and then use MPI_Gather to collect the results back into an array in process 0. [15 minutes – 8 Marks]  

**Question 5 - CLO 3**  
a) How can the following piece of code be modified to prevent a deadlock, given that process i sends a message to process i+1 (modulo the number of processes) and receives a message from process i-1 (modulo the number of processes), and considering that only blocking MPI_Send is used. Provide a solution that ensures no process is indefinitely waiting, taking into account the circular communication pattern among the processes. [18 minutes – 12 Marks]  
```cpp
int a[10], b[10], npes, myrank;
MPI_Status status;
...
```


![Diagram showing process i sending to i+1 and receiving from i-1](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    i --> i+1
    i-1 --> i
```

- The diagram shows a node labeled `i` receiving from `i-1` and sending to `i+1`.
- Arrows indicate directed communication: `i-1 → i` and `i → i+1`.
- This represents a linear process or communication chain where each node interacts with its immediate neighbors.

</details>


Spring 2024  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

MPI_Comm_size(MPI_COMM_WORLD, &npes);  
MPI_Comm_rank(MPI_COMM_WORLD, &myrank);  
MPI_Send(a, 10, MPI_INT, (myrank+1)%npes, 1, MPI_COMM_WORLD);  
MPI_Recv(b, 10, MPI_INT, (myrank-1+npes)%npes, 1, MPI_COMM_WORLD);  

b) Will the following MPI code run successfully? If yes, what will be the output? If not, how can you correct it to ensure it runs successfully and displays the correct output? [12 minutes – 8 Marks]  

```cpp
#include <mpi.h>
#include <stdio.h>

int main(int argc, char *argv[]) {
    int myRank, mySize, n;

    MPI_Comm_rank(MPI_COMM_WORLD, &myRank);
    MPI_Comm_size(MPI_COMM_WORLD, &mySize);

    if (myRank == 0) {
        // Originating Process
        int x = 0;
        x++;
        MPI_Send(&x, 1, MPI_INT, myRank + 1, 123, MPI_COMM_WORLD);
    } else if (myRank > 0 && myRank < n - 1) {
        int x;
        MPI_Recv(&x, 1, MPI_INT, myRank - 1, 123, MPI_COMM_WORLD, MPI_STATUS_IGNORE);
        x++;
        MPI_Send(&x, 1, MPI_INT, myRank + 1, 123, MPI_COMM_WORLD);
    } else if (myRank == n - 1) {
        int x;
        MPI_Recv(&x, 1, MPI_INT, myRank - 1, 123, MPI_COMM_WORLD, MPI_STATUS_IGNORE);
        printf("Incremented to %d\n", x++);
    }

    return 0;
}
```
