# final

# NATIONAL UNIVERSITY  
OF COMPUTER & EMERGING SCIENCES  
PESHAWAR CAMPUS  

---

**Name:**  
**Semester:** Spring 2022  
**Time allowed:** 180 mins  
**Course:** CS2006 Operating Systems  
**Examination:** Final  
**Total marks:** 50  
**Weight:** ×  
**Date:** June 2022  
**Instructor:** Nauman  

---

| Q. No.: | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | Sum | Sign |
|---------|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|----|----|----|-----|------|
| Scored: |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |    |    |    |    |     |      |
| Total:  | 1 | 1 | 1 | 2 | 2 | 3 | 4 | 4 | 4 | 3  | 2  | 3  | 3  | 4  | 3  | 2  | 3  | 3  | 2  | 39  | N.   |

---

## Important instructions:

1. Attempt all questions on the question sheet.
2. Write neatly. If your words are illegible, you will receive no points for your answer.
3. Answer the questions as concisely as possible. Keep your text within the provided space.
4. Think about the question before answering. You have a lot of time to solve the paper but every question would require time to see what the examiner wants. Do not rush.
5. In case of objective type questions, more than one options might apply.

---

### 1. Single processor kernels are free from race conditions.  
☑ True  □ False  

### 2. Which of the following are essential prerequisites for running processes simultaneously.  
□ preemption  ☑ semaphores  □ process scheduling  □ deadlock avoidance  

### 3. The BIOS has support for several modern filesystems.  
□ True  ☑ False  

### 4. What is the primary difference between the microkernel architecture and modular architecture of kernels?  
In microkernel, all those things which need security are in microkernel, but is it difficult to implement, while in modular, there are different modules for different devices and it is mostly used over microkernel.

---

CS2006 Operating Systems (Spring 2022 - Final)

<!-- page 2 -->

5. Differentiate between a virtual machine and a virtual machine monitor.

Virtual machine is used to run different programs on a single hardware device. But virtual machine also need an o.s. to run which is provided by the virtual machine monitor.

6. Explain how, by saving the PCB, we can save the complete state of a process associated with that PCB.

As PCB (process control block) contain the information of the process like process Id, file descriptors etc. So if we save the PCB all the things in the PCB are also saved. So the complete state of a process is also saved by saving PCB.

7. How does the Intel architecture prevent user-mode applications from executing privileged instructions. Similarly, how is OS allowed to execute the same instructions?


![Diagram showing two paths: one from "instruction" to "kernel mode" to "executed", and another from "instruction" to "user mode" to "mode switch" to "executed"](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[instruction] --> B[kernel mode]
    B --> C[executed]
    A --> D[user mode]
    D --> E[mode switch]
    E --> F[executed]
```

- Two parallel execution paths originate from the same "instruction" node.
- Top path: instruction → kernel mode → executed (direct execution).
- Bottom path: instruction → user mode → mode switch → executed (requires mode transition).

</details>


There is a concept of context mode switch that is in user mode. users don't have the authority to run an instruction. In other words, user mode is low privileged mode and the same instruction is executed in kernel mode because kernel mode is high privileged mode.

CS2006 Operating Systems (Spring 2022 - Final)

<!-- page 3 -->

8. Explain the role of a high-level C library in system call implementation.

9. Which system call is used to create child processes. Is it necessary for a parent process to wait for the child to finish before it can proceed with its own execution?

10. How does a program turn into a process? Which process state does the process enter at first?

CS2006 Operating Systems (Spring 2022 - Final) Page 3 of 6

<!-- page 4 -->

11. Performance overhead is involved in a CPU or context switch. Explain.


![diagram showing three boxes connected by arrows with label "context switch"](assets/fig_p04_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Stack1] --> B[CPU]
    B --> C[Stack2]
    C -->|context switch| A
    A -->|context switch| C
```

- The diagram shows a CPU switching context between two stacks (Stack1 and Stack2).
- Bidirectional arrows indicate the CPU can switch from either stack to the other.
- The curved arrow labeled "context switch" emphasizes the transition between the two stacks.

</details>


Due to the context, all the registers are stored and again they are loaded, so it is time consuming. If context switch is frequently used, it will take a lot of CPU time.

Score  
2/2

12. What is the relation between a ready queue and wait queue? How can a process transition from the ready queue to wait queue?

Ready queue contains the processes which are going to be executed, in other words, which are in ready state, and wait queue contains the processes which are in sleep/sleep/blocked state. When a process is running and it takes I/O, it is moved to the wait queue.

Score  
3/3

13. What is the main advantage of using thread pools instead of creating threads as they are needed?

Time consuming, just create some threads at once and reused them again and again, and if all threads are busy, wait for them to get free.

Score  
3/3

CS2006 Operating Systems (Spring 2022 - Final) Page 4 of 6

<!-- page 5 -->

14. The following code is used to acquire a lock for entering a critical section:

```text
while (locked) ;
locked = 1;
/* do critical section */
locked = 0;
```

We say that ‘there is a race condition in setting the lock’. Explain what that means and how it is resolved with the help of hardware.

15. How does changing the time quantum affect the working of a round-robin scheduling algorithm? What happens when the quantum is extremely large and when it is extremely small?

16. If the ‘shortest remaining time first’ algorithm provides optimal wait time, why isn’t it always used?

17. Given an address space of 32-bits, a page size of 4k (12 bits reserved for the offset) and the following page table, calculate the physical address accessed when the process issues a load operator on the address: 0x00003010

| Page | Frame     |
|------|-----------|
| 0    | 0x040A1   |
| 1    | 0x01431   |
| 2    | 0x7A8B3   |
| 3    | 0x08A6C   |
| 4    | 0x0D834   |
| 5    | 0xA93C7   |
| 6    | 0x87C65   |

CS2006 Operating Systems (Spring 2022 - Final)

<!-- page 6 -->


![Diagram showing process logical address, page table, physical address calculation, and RAM access](assets/fig_p06_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Process] -->|0x00003010<br>logical address| B[Page Table]
    B -->|Page Table Entry for page 3: 0x02A6C| C[0x02A6C 010]
    C -->|physical Address| D[RAM]
    D -->|0x02A6C010| E[RAM content]

    subgraph Page Table
        B -->|P| F[0x040A1]
        B -->|1| G[0x01431]
        B -->|2| H[0x7A8B3]
        B -->|3| I[0x02A6C]
        B -->|4| J[0x0D834]
        B -->|5| K[0x1A93C7]
        B -->|6| L[0x37C65]
    end

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#f9f,stroke:#333,stroke-width:2px
    style D fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#f9f,stroke:#333,stroke-width:2px
```

- The diagram illustrates virtual memory addressing: a logical address (0x00003010) is split into page number (3) and offset (010).
- Page table maps page 3 to frame 0x02A6C, forming physical address 0x02A6C010.
- The physical address accesses RAM at location 0x02A6C010.

</details>


15. Explain the functionality of the MMU when it involves calculation through the base and limit register for segmentation.


![Diagram showing CPU, logical address, limit register, base register, RAM, and address calculation logic](assets/fig_p06_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    CPU[CPU] -->|logical Address| Check{<}
    Check -->|Trap| Trap[Trap]
    Check --> Adder
    LimitRegister[Limit Register] --> Check
    BaseRegister[Base Register] --> Adder
    Adder -->|+| RAM[RAM]
```

- The diamond node `Check` represents a comparison: if logical address ≥ limit, a trap is issued.
- The circle node `Adder` represents addition: physical address = base address + logical address.
- The diagram illustrates a simple memory protection and address translation mechanism using base and limit registers.

</details>


The CPU sends logical address to the limit register, checks its limit. If it's greater than limit, then issue trap; else, physical address is the sum of base address and logical address.

The logical address first checks its limit. If it is greater than limit, issue trap; otherwise, add with base and fetch the data from RAM.

19. Name two page replacement policies used in the implementation of virtual memory.

First In First Out: Replace with process who come earlier.  
Least Recent Replacement: Replace with least timestamp process.

CS2606 Operating Systems (Spring 2022 - Final)

<!-- page 7 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** Spring 2019  
**Time Allowed:** 3:00 hours  
**Course:** Operating Systems  

**Examination:** Final  
**Total Marks:** 50  
**Weightage:** 50  
**Date:** 27-5-2019  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1.

**(a)** Differentiate between:  
1. Swapping and I/O Bound Processes  
2. Zombie Process and Threads  

**(b)** In five state process model, how we can implement the blocked state and what is the way to minimize the searching of process in side blocked state.  

**(c)** What is file descriptive table and how it is maintained and associated with a process.  

---

## Q2.

Given is sequence of page reference string:  
`1, 2, 3, 4, 2, 1, 5, 6, 2, 1, 2, 3, 7, 6, 3, 2, 1, 2, 3, 6`  

Consider system has seven frames available? Remember all frames are initially empty, so your first pages will all cost one fault each. Considering page replacement policies: **LRU**, **FIFO** and **Optimal**, answer the following queries.

**(a)** Provide number of page faults generated by each policy at the end of reference string.  

**(b)** Provide status of frames containing pages for each policy at the end of reference string.  

---

## Q3.

**(a)** Write a program to make three functions "Even", "Odd" and "Prime". Functions will print first N even, odd and prime numbers, where N is passed as an argument. Convert these functions to threads and execute them.  

**(b)** In part (a) above if we run these threads for a large value of N, sequences will intermix with one another that is there will be some prime numbers, even numbers then prime then odd then even again and so on. You have to modify the code in a way that first of all prime numbers should print on the screen followed by odd and then even numbers. Justify your solution with brief overview.  

---

## Q4.

**(a)** What are the four necessary conditions for deadlock to be held? Explain in detail how we can find out if there circular wait condition will arise in the system or not. Give proper example.  

**(b)** What is a difference between `fork()` and `execv()` system calls. Use proper programming example to elaborate the difference between the two system calls.  

**(c)** Differentiate between Page and Frame.  

---

**Paper Name:** Operating System

<!-- page 8 -->

Q5. Consider the following set of processes, with the length of the CPU-burst time given in milli seconds.

| Process | Burst Time | Priority | Arrival Time |
|---------|------------|----------|--------------|
| P1      | 8          | 2        | 0            |
| P2      | 5          | 1        | 3            |
| P3      | 2          | 3        | 4            |
| P4      | 10         | 4        | 6            |
| P5      | 5          | 5        | 2            |

(a) Draw Gantt charts illustrating the execution of these processes using SJF, a non-preemptive priority (a smaller priority number implies a higher priority), and RR (quantum = 3) scheduling.

(b) What is the turnaround time of each process for each of the scheduling algorithms in part a?

(c) Which of the schedules in part a results in the minimal average waiting time (over all processes)?

Paper Name: Operating System
