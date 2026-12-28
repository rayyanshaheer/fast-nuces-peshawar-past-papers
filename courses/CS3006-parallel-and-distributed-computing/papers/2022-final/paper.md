# 2022-final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Fall – 2022  
**Time Allowed:** 3:00 hour  
**Course:** Parallel & Distributed Computing  
**Examination:** Final  
**Total Marks:** 70 Weightage: 50  
**Date:** December ____, 2022  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions. All questions carry equal marks

---

## Question 1. Lamport Logical clock: Consider the following event diagram where messages are exchanged among a set of three processes. [CLO1]


![Event diagram with three horizontal timelines labeled with events a, b, c, d, e, f, g, h, k and associated Lamport clock values](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    a[1] --> b[2]
    b --> c[3]
    c --> d[4]
    d --> f[5]
    e[1] --> i[2]
    i --> g[3]
    g --> f
    g --> k[5]
    k --> h[6]
    h --> h
    f --> k
    style a fill:#fff,stroke:#333,stroke-width:2px
    style b fill:#fff,stroke:#333,stroke-width:2px
    style c fill:#fff,stroke:#333,stroke-width:2px
    style d fill:#fff,stroke:#333,stroke-width:2px
    style e fill:#fff,stroke:#333,stroke-width:2px
    style f fill:#fff,stroke:#333,stroke-width:2px
    style g fill:#fff,stroke:#333,stroke-width:2px
    style h fill:#fff,stroke:#333,stroke-width:2px
    style i fill:#fff,stroke:#333,stroke-width:2px
    style k fill:#fff,stroke:#333,stroke-width:2px
```

- Events are arranged on three parallel timelines (top, middle, bottom).
- Each event node is labeled with its Lamport clock value (e.g., `a[1]`).
- Arrows represent message sends/receives; the Lamport clock of the receiving event is computed as `max(sender_clock, receiver_clock) + 1`.
- Example: `b[2]` sends to `c`, so `c`'s clock is `max(2,0)+1 = 3`.
- The diagram shows causal dependencies and clock propagation across processes.

</details>


1. Verify the labels of all events with Lamport scalar clocks. Assume that the clocks are all set to zero at the beginning.
2. Name 2 causally connected events correctly identified by Lamport scalar clocks.
3. Can we prove that b and i to be concurrent with Lamport’s scalar clock? a. Yes b. No Explain?

---

## Question 2. Contention occurs when both the Instruction Prefetcher and the Execution Unit simultaneously require access to the cache. In that case, the Prefetcher is stalled while the Execution Unit’s data access takes place. Suggest a logical solution to avoid this problem. [CLO1]

---

## Question 3. Define and explain the following concepts with appropriate examples: Instruction Level Parallelism and Machine Parallelism and Register Renaming Technique [CLO2]

---

## Question 4. Given the diagram of Instruction execution below. Elaborate what steps are taken in execute and interrupt steps. [CLO3]


![Flowchart showing Fetch Cycle, Execute Cycle, and Interrupt Cycle with boxes: START → Fetch Next Instruction → Execute Instruction → HALT, and a branch to Check for Interrupt; Process Interrupt with Interrupts Disabled and Interrupts Enabled labels](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Fetch Next Instruction] --> B[Execute Instruction]
    B --> C[Check for Interrupt; Process Interrupt]
    C --> A
    B --> D[HALT]
    style A fill:#f9f9f9,stroke:#333,stroke-width:2px
    style B fill:#f9f9f9,stroke:#333,stroke-width:2px
    style C fill:#f9f9f9,stroke:#333,stroke-width:2px
    style D fill:#f9f9f9,stroke:#333,stroke-width:2px,stroke-dasharray:5 5

    subgraph Fetch Cycle
        A
    end

    subgraph Execute Cycle
        B
    end

    subgraph Interrupt Cycle
        C
    end

    B -->|Interrupts Disabled| A
    B -->|Interrupts Enabled| C
```

- The diagram shows a CPU instruction cycle with three phases: Fetch, Execute, and Interrupt.
- After executing an instruction, interrupts are enabled, allowing a transition to the Interrupt Cycle if needed.
- If no interrupt occurs, the cycle loops back to Fetch Next Instruction.
- The HALT state is a terminal state reached after executing an instruction without triggering an interrupt.

</details>


---

Paper Name: Parallel & Distributed Computing

<!-- page 2 -->

Question 5. Assume the use of a four-stage pipeline: fetch, decode/issue, execute, write back. Assume that all pipeline stages take one clock cycle except for the execute stage. For simple integer arithmetic and logical instructions, the execute stage takes one cycle, but for a LOAD from memory, five cycles are consumed in the execute stage. If we have a simple scalar pipeline but allow out-of-order execution, we can construct the following table for the execution of the first seven instructions:

| Instruction       | Fetch | Decode | Execute | Writeback |
|-------------------|-------|--------|---------|-----------|
| 0 ADD r3, r1, r2  | 0     | 1      | 2       | 3         |
| 1 LOAD r6, [r3]   | 1     | 2      | 4       | 9         |
| 2 AND r7, r5, 3   | 2     | 3      | 5       | 10        |
| 3 ADD r1, r6, r0  | 3     | 4      | 11      | 12        |
| 4 SRL r7, r0, 8   | 4     | 5      | 12      | 13        |
| 5 OR r2, r4, r7   | 5     | 6      | 14      | 15        |
| 6 SUB r5, r3, r4  | 6     | 7      | 15      | 16        |
| 7 ADD r0, r1, 10  | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 8 LOAD r6, [r5]   | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 9 SUB r2, r1, r6  | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 10 AND r3, r7, 15 | [SHADED] | [SHADED] | [SHADED] | [SHADED] |

The entries under the four pipeline stages indicate the clock cycle at which each instruction begins each phase. In this program, the second ADD instruction (instruction 3) depends on the LOAD instruction (instruction 1) for one of its operands, r6. Because the LOAD instruction takes five clock cycles, and the issue logic encounters the dependent ADD instruction after two clocks, the issue logic must delay the ADD instruction for three clock cycles. With an out-of-order capability, the processor can stall instruction 3 at clock cycle 4, and then move on to issue the following three independent instructions, which enter execution at clocks 6, 8, and 9. The LOAD finishes execution at clock 9, and so the dependent ADD can be launched into execution on clock 10. Complete the preceding table assuming no out-of-order capability. What are the savings using the capability? [CLO4]

Question 6. Under what scenario can two threads be assigned the same token in the bakery algorithm? How can this issue be resolved? [CLO5]

Question 7. You must have heard about the problem where two threads have to print out PING and PONG one after each other. How can this be done using the techniques you have studied (code also). [CLO5]

Paper Name: Parallel & Distributed Computing
