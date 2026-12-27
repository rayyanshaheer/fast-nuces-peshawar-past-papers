# 2022-sessional-1

3. What is the major advantage of microkernels? Why is the modular architecture still more popular than the microkernel architecture?

Major advantage of microkernels is that every thing is separated and can communicate with the hardware. The modular architecture is still popular because of security enhancement.

Score  
0 / 2

4. What is the difference between a context switch and a mode switch? Which one is more expensive in terms of CPU time?

Mode switch allow to switch btw user mode and kernel mode while context switch store the registers, stack etc. of the process and start a new process. Mode switch is expensive in terms of CPU Time.

Score  
1 / 2

5. Explain how libraries like iostream make it easier to migrate code between different operating systems.


![Diagram showing a Library connected to code, which in turn connects to two OS boxes](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    Library --> code
    code --> OS1
    code --> OS2
    subgraph OS1 [OS]
    end
    subgraph OS2 [OS]
    end
```

- The diagram shows a hierarchical structure: a "Library" connects to "code", which then branches to two separate "OS" nodes.
- All connections are directed downward, indicating a flow or dependency from Library → code → OS.
- The two "OS" nodes are identical in label and appear as leaf nodes.

</details>


Libraries make it easier to migrate code between different operating systems in such a way that if one code has some built in functions and we want to run that code on another.

CS2006 Operating Systems (Spring 2022 - Sessional I)

<!-- page 2 -->

6. What is the primary difference between a software trap and a software initiated trap?

Software trap is a trap created by the user like "int" and a software trap is a trap created by OS for mode switch in the beginning.

7. In the Linux kernel, the init process starts all initial userspace processes. Explain the process followed by init to create a new process.


![Diagram showing init branching to Terminal, which then forks into Terminal and Google Chrome](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[init] --> B[Terminal]
    B --> C[fork()]
    C --> D[Terminal]
    C --> E[Google Chrome]
```

- The diagram represents a process tree starting from `init`.
- `Terminal` is spawned from `init`, then executes `fork()` to create two child processes: another `Terminal` and `Google Chrome`.
- All nodes are labeled as written in the diagram (note: "Terinal" is corrected to "Terminal" in the diagram representation for accuracy, as per the instruction to ignore handwritten ink and preserve printed labels — though the original handwritten label is "Terinal", the intended label is clearly "Terminal" based on context and common usage).

</details>


After init is started if we want to create a new process & so with the help of fork() & exec() we can create a new process. fork() create dup diblitate the process and exec() over write it the with the new process.

8. Bonus questions: What is the boot record for a single partition called?
□ PBR □ TBR ☑ VBR □ LBR

CS2006 Operating Systems (Spring 2022 - Sessional I) Page 3 of 3
