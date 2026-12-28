# 2025-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Operating Systems (CS2006) Final- Exam  
Date: 2nd June 2025  
Course Instructor(s)  
Dr. Muhammad Amin  
Total Time (Hrs): 3  
Total Marks: 80  
Total Questions: 6  

Roll No  
Section  
Student Signature  

Attempt all the questions.  

CLO #1: Describe, discuss and analyze, services provided by the modern Operating Systems.  

Q1. [20 marks]  
Two important facilities provided by a conventional operating system (OS) are protection between different parts of the system, convenient programming interfaces by abstraction from the basic facilities exposed by the hardware. Illustrate how these facilities are provided for the following four resources. In each case you should describe how protection is enforced and outline the interface that the hardware provides to the OS and an interface that the OS may provide to an application:  

(i) ordering the processes for CPU in terms of time.  

(ii) access to a device, such as a serial or parallel data port.  

(iii) storage of data and code in memory.  

(iv) What system calls must be executed by a command interpreter or shell in order to start a new process on a UNIX system.  

CLO #2: Understand, design and implement solutions employing concepts of Processes and Threads.  

Q2: [10 marks]  
Following code fragments are given in the context of BUSY WAITING. Read the codes and identify the problem in it and devise (Write code) a solution via TSL. Mention which critical section conditions are violated here, if any.  

Process 1  
while(TRUE)  
{  
    // wait  
    while (turn != 1);  
    critical_section();  
    turn = 2;  
    noncritical_section();  
}  

Process 2  
while(TRUE)  
{  
    // wait  
    while (turn != 2);  
    critical_section();  
    turn = 1;  
    noncritical_section();  
}  

Q3: Explain and write what the output will be at LINE A.

<!-- page 2 -->

Peshawar Campus

```cpp
#include <sys/types.h>
#include <stdio.h>
#include <unistd.h>

int value = 5;

int main()
{
    pid_t pid;
    pid = fork();

    if (pid == 0) { /* child process */
        value += 15;
        return 0;
    }
    else if (pid > 0) { /* parent process */
        wait(NULL);
        printf("PARENT: value = %d", value); /* LINE A */
        return 0;
    }
}
```

CLO #3: Compare and contrast the commonly used for scheduling tasks in operating systems and analyze different synchronization issues and implement synchronization mechanisms like Semaphores, Monitors

Q4: [10 marks]

Consider the following set of processes, with the length of the CPU burst time given in millisecond

| Process | Burst Time | Priority |
|---------|------------|----------|
| P₁      | 2          | 2        |
| P₂      | 1          | 1        |
| P₃      | 8          | 4        |
| P₄      | 4          | 2        |
| P₅      | 5          | 3        |

The processes are assumed to have arrived in the order P₁, P₂, P₃, P₄, P₅, all at time 0.

a. Draw three Gantt charts that illustrate the execution of these processes using the following scheduling algorithms: FCFS, SJF, and RR (quantum = 2).

b. What is the turnaround time of each process for each of the scheduling algorithms in part a?

c. What is the waiting time of each process for each of these scheduling algorithms?

d. Which of the algorithms results in the minimum average waiting time (over all processes)?

Q5: Solve the producer/Consumer Problem which satisfies the following conditions with the help of Semaphores (Give complete code): [10 marks]

- Consumer must wait for producer to fill buffers, if none full (scheduling constraint)
- Producer must wait for consumer to empty buffers, if all full (scheduling constraint)
- Only one thread can manipulate buffer queue at a time (mutual exclusion)
- Use a separate semaphore for each constraint

2025 Department of Computer Science Page 2 of 3

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO #4:** Understand the operating system’s resource management techniques, dead lock management techniques, memory management and Virtualization techniques.

---

**Q6:**  
[20 marks]  
The following graph is given in the context of Deadlock detection. Identify:  

- is there a Deadlock?  
- Use the depth first Search cycle detection algorithm.  
- If there’s a cycle there’s a deadlock, then identify all the steps to detect the deadlock.


![Directed graph with circular and rectangular nodes labeled R, A, C, S, D, T, E, V, G, W, F, U, B, and directed edges between them](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    R --> A
    A --> S
    C --> S
    F --> S
    W --> F
    D --> S
    D --> T
    B --> T
    T --> E
    E --> V
    V --> G
    U --> D
    G --> U
```

- Nodes are either circular (A, B, C, D, E, F, G) or rectangular (R, S, T, U, V, W).
- All edges are directed as shown in the diagram.
- The graph contains a cycle: G → U → D → S → F → W → F (no, wait — correction: G → U → D → S → F → W → F is not a cycle; W → F → S → D → U → G → V → E → T → D — this forms a cycle: D → T → E → V → G → U → D). So the cycle is D → T → E → V → G → U → D.

</details>
