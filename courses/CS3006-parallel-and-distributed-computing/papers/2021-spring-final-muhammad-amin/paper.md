# 2021-spring-final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** _________________________  
**Program:** BS (CS)  
**Semester:** Spring – 2021  
**Time Allowed:** 3:00 hour  
**Course:** Parallel & Distributed Computing  
**Examination:** Final  
**Total Marks:** 80 Weightage: 50  
**Date:** June __, 2021  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions. *All questions carry equal marks*

---

## Question 1. Lamport Logical clock: Consider the following event diagram where messages are exchanged among a set of three processes.


![Event diagram with three horizontal timelines labeled a, c, e; events labeled b, c, d, e, f, g, h, i, k with timestamps and max calculations shown](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a[1] --> b[2]
    b --> c[3]
    c --> d[4]
    d --> f[5]
    d --> g[3]
    g --> f
    f --> h[4]
    f --> k[5]
    e[1] --> i[2]
    i --> g
    i --> k
    h --> k
```

- Events are labeled with letters (a, b, c, ..., k) and assigned Lamport timestamps (1, 2, 3, 4, 5) based on causal ordering.
- Timestamps are computed using `max(previous_timestamp, received_timestamp) + 1` for message reception (e.g., `max(0,2)+1=3` for event c).
- Three horizontal timelines represent three processes; events on each timeline are ordered left to right.
- Arrows represent message sends/receives between processes.

</details>


1. Verify the labels of all events with Lamport scalar clocks. Assume that the clocks are all set to zero at the beginning.
2. Name 2 causally connected events correctly identified by Lamport scalar clocks.
3. Can we prove that b and i to be concurrent with Lamport’s scalar clock? a. Yes b. No Explain?

---

## Question 2. Contention occurs when both the Instruction Prefetcher and the Execution Unit simultaneously require access to the cache. In that case, the Prefetcher is stalled while the Execution Unit’s data access takes place. Suggest a logical solution to avoid this problem.

---

## Question 3. Define and explain the following concepts with appropriate examples:

a) Instruction Level Parallelism and Machine Parallelism  
b) Register Renaming Technique

---

## Question 4. Given the diagram of Instruction execution below. Elaborate what steps are taken in execute and interrupt steps.


![Flowchart showing START → Fetch Next Instruction → Execute Instruction → HALT, with branches to Interrupt Cycle: Check for Interrupt; Process Interrupt, and feedback loops with Interrupts Disabled/Enabled](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[START] --> B[Fetch Next Instruction]
    B --> C[Execute Instruction]
    C --> D[HALT]
    C --> E[Check for Interrupt; Process Interrupt]
    E --> B
    C -->|Interrupts Enabled| E
    B -->|Interrupts Disabled| C
```

- The flowchart depicts a CPU instruction cycle with three main phases: Fetch, Execute, and Interrupt.
- After executing an instruction, the system checks for interrupts if enabled; otherwise, it proceeds to the next instruction.
- The "Interrupts Disabled" label indicates that interrupts are blocked during the fetch phase.
- The "Interrupts Enabled" label indicates that interrupts are checked after instruction execution.
- The diagram loops back from the interrupt cycle to the fetch phase, resuming normal operation.

</details>


---

Paper Name: Parallel & Distributed Computing
