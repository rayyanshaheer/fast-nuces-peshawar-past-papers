# legacy-unsorted

National University  
of Computer & Emerging Sciences FAST, Islamabad Campus

**Exam:** Midterm  
**Program:** BS (CS) Section: A & B  
**Semester:** Spring 2016  
**Course:** Operating Systems  
**Time Allowed:** 60 hour  
**Total Marks:** 45  
**Weightage:** 15%  
**Instructor:** Muhammad Amin

---

**NOTE:** Attempt all questions.

---

**Question 1 [Parallel Algorithms]**

Consider a process with four threads. Assume some data (thread) items on a single-processor parallel machine. Your task is to implement a multithreaded sorting algorithm. Discuss the steps and draw a complete picture how this could be achieved.

---

**Question 2**

List the 3 most important attributes that an operating system maintains to keep track of performance and resource usage.

---

**Question 3**

List 2 reasons why the scheduling of processes and threads on a multi-processor system is more complicated than scheduling them on a uni-processor system.

In UNIX, suppose that a parent process and its child wish to establish two-way communication. Show how this can be accomplished using pipes.

---

**Question 4**

The output on the next page is from a light-level Linux system on the recent weekend. Use the output and your knowledge of Linux systems to answer the following questions.

(a) (1 mark) Do any distinct users are logged in on this system?

(b) (1 mark) How many distinct users are currently present on this system?

(c) (1 mark) How much physical memory (RAM) does the parent process use?

(d) (1 mark) What percentage (approximately) of the memory is currently in use?

(e) (1 mark) Which process (PID or name) is currently consuming the most memory?

(f) (1 mark) Which process (PID or name) is the oldest process on the system?

(g) (1 mark) Which process (PID or name) has created the most child processes?

---


Paper Name: Operating Systems

<!-- page 2 -->

**Paper Name:** Operating Systems  

---


![Event queue diagram showing Ready Queue, Process, and multiple event queues (Event 1 Queue, Event 2 Queue, ..., Event n Queue) with arrows indicating Acquire, Dispatch, Release, and Wait operations](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Ready Queue] -->|Dispatch| B[Processor]
    B -->|Release| A
    B -->|Timewait| C[Event 1 Queue]
    B -->|Timewait| D[Event 2 Queue]
    B -->|Timewait| E[Event n Queue]
    C -->|Event 1 Wait| F[Event 1 Queue]
    D -->|Event 2 Wait| G[Event 2 Queue]
    E -->|Event n Wait| H[Event n Queue]
    F -->|Occurs| I[Event 1 Queue]
    G -->|Occurs| J[Event 2 Queue]
    H -->|Occurs| K[Event n Queue]
    I -->|Admit| A
    J -->|Admit| A
    K -->|Admit| A
```

- The diagram shows a process scheduler with a Ready Queue and multiple event queues (Event 1 to Event n).
- Processes are dispatched to the Processor, which can wait for events by entering the corresponding event queue.
- When an event occurs, the process is admitted back to the Ready Queue.
- The "Occurs" arrows indicate event triggers that wake up waiting processes.
- The "Admit" arrows represent the process being moved back to the Ready Queue after an event.

</details>


---

**Q3.** The following figure illustrates that a process may be blocked and placed into the corresponding event queue due to waiting for an event (a specific type) but it suggests that a process can only be in one event queue at a time. However, it is possible that a process wants to wait on more than one event at the same time. For example, a process may need to transfer data from one device to another. In this case, it may request both devices at once and wait until both are available for use. Another example is that a network application may wait on multiple sockets until data packets arrive at any of them.

**a)** What is the structure of each node of the event queue? [4]  
**b)** How would you modify the node structure of each queue to support this new feature? [6]

---

**c)** Write a program that spawns two child processes. The "first child" process prints the message "Hi! I am my process ID is:" and the "second child" process prints the message "Hi! I am second child and my process ID is:". After creating the child processes, the parent should wait for "first child" to terminate. The parent process is terminated after the first child terminates. [12]

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO 2:** Analyze and evaluate the algorithms of the core functions of the Operating Systems and explain the major performance issues with regard to the core functions.

---

**Q3:** Consider the arrival and CPU burst times for the following four processes.  

[Marks: 15]

| Process | Arrival Time | CPU Burst Time |
|---------|--------------|----------------|
| P₁      | 0            | 6              |
| P₂      | 5            | 2              |
| P₃      | 5            | 5              |
| P₄      | 6            | 3              |

Build two separate Gantt Charts to depict the execution order of these four processes for:  

a. Shortest Job First Scheduling  

b. Shortest Remaining Time First Scheduling  

Also calculate the average turnaround time and average response time of these processes for both above-mentioned algorithms.

---

**Q4:** Suppose that a system has three resource types: A, B and C – having a total of 5, 6 and 7 instances respectively. Also suppose that the system has a total of four threads whose resource usage is given below.  

[Marks: 15]

| Threads | Max        | Need        |
|---------|------------|-------------|
| T₀      | 1 2 3      | 1 1 1       |
| T₁      | 2 3 3      | 1 1 1       |
| T₂      | 5 5 5      | 3 4 4       |
| T₃      | 4 4 6      | 3 3 4       |

After applying the necessary operations to compute the required vectors / matrices, use the Banker’s Algorithm to determine whether the system will remain in a safe state or not. You must dry run the algorithm to determine the safe state, if any.

---

**Q5:** Suppose that a system using paging has:  
- A logical address space of 64 bytes  
- A physical address space of 1024 bytes  
- A page size of 16 bytes  

Considering the above information and the given figure, calculate the following:  

[Marks: 10]


![Supporting Figure for Q5 showing a logical address split into 'page number' (p) and 'page offset' (d), with 'm-n' bits for page number and 'n' bits for offset](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[page number] -->|m-n bits| B(p)
    C[page offset] -->|n bits| D(d)
```

- The diagram shows a logical address split into two parts: "page number" (labeled `p`) and "page offset" (labeled `d`).
- The "page number" occupies `m-n` bits, and the "page offset" occupies `n` bits.
- The structure is a horizontal split with labels above each segment.

</details>


a. The length of the physical address in bits, along with the number of bits reserved for frame number and offset respectively  

b. The length of the logical address in bits, along with the number of bits reserved for page number and offset respectively  

c. The amount of internal and external fragmentation caused by a process requiring 40 bytes of memory, if any
