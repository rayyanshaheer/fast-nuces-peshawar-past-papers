# legacy-unsorted

The entries under the four pipeline stages indicate the clock cycle at which each instruction begins each phase. In this program, the second ADD instruction (instruction 3) depends on the LOAD instruction (instruction 1) for one of its operands, r6. Because the LOAD instruction takes five clock cycles, and the issue logic encounters the dependent ADD instruction after two clocks, the issue logic must delay the ADD instruction for three clock cycles. With an out-of-order capability, the processor can stall instruction 3 at clock cycle 4, and then move on to issue the following three independent instructions, which enter execution at clocks 6, 8, and 9. The LOAD finishes execution at clock 9, and so the dependent ADD can be launched into execution on clock 10. Complete the preceding table assuming no cut-of-order capability. What is the savings using the capability

Question 6. The program below uses six temporary variables a, b, c, d, e, f.

```text
a = 1, b = 10, c = 20, d = a*b, e = c*d, f = c*e, b = c*e, e = b*f, d = b*e
return d+f
```

Assuming that all operations take their operands from registers, what is the minimum number of registers needed to execute this program?

Question 7. A computer system has an L1 cache, an L2 cache, and a main memory unit connected as shown below. The block size in L1 cache is 4 words. The block size in L2 cache is 16 words. The memory access times are 2 nanoseconds, 20 nanoseconds and 200 nanoseconds for L1 cache, L2 cache and main memory unit respectively.


![Diagram showing L1 Cache connected to L2 Cache via a 4-word Data Bus, and L2 Cache connected to Main Memory via a 4-word Data Bus](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[L1 Cache] -- Data Bus<br>4 words --> B[L2 Cache]
    B -- Data Bus<br>4 words --> C[Main Memory]
```

- The diagram shows a hierarchical memory system with bidirectional data buses.
- Each data bus transfers 4 words between components.
- Arrows indicate bidirectional communication (though drawn as single arrows, the labels imply two-way flow).

</details>


When there is a miss in L1 cache and a hit in L2 cache, a block is transferred from L2 cache to L1 cache. What is the time taken for this transfer?

Question 8. With the diagram and data in previous question 7. When there is a miss in both L1 cache and L2 cache, first a block is transferred from main memory to L2 cache; and then a block is transferred from L2 cache to L1 cache. What is the total time taken for these transfers?

Question 9. Consider a 4-way set associative cache consisting of 128 lines with a line size of 64 words. The CPU generates a 20-bit address of a word in main memory. The number of bits in the TAG, LINE and WORD fields are respectively:

Question 10. Assume that for a certain processor, a read request takes 50 nanoseconds on a cache miss and 5 nanoseconds on a cache hit. Suppose while running a program, it was observed that 80% of the processor's read requests result in a cache hit. The average read access time in nanoseconds is?

Computer Architecture
Scanned by CamScanner

<!-- page 2 -->

Figure 3.5 Example of Program Execution (contents of memory and registers in hexadecimal)


![Diagram showing memory and CPU registers at Steps 1 through 6 of program execution, with hexadecimal values for memory locations 300-302, 940-941 and CPU registers PC, AC, IR, and annotations for data transfer and arithmetic operation 3+2=5](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Step 1
        A[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        B[CPU registers: PC=300, AC=, IR=1940]
        A --> B
    end

    subgraph Step 2
        C[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        D[CPU registers: PC=301, AC=0003, IR=1940]
        C --> D
    end

    subgraph Step 3
        E[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        F[CPU registers: PC=301, AC=0003, IR=5941]
        E --> F
    end

    subgraph Step 4
        G[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        H[CPU registers: PC=302, AC=0005, IR=5941]
        G --> H
        I[3 + 2 = 5]
        H --> I
    end

    subgraph Step 5
        J[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        K[CPU registers: PC=302, AC=0005, IR=2941]
        J --> K
    end

    subgraph Step 6
        L[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0005]
        M[CPU registers: PC=303, AC=0005, IR=2941]
        K --> L
        L --> M
    end

    A --> C
    C --> E
    E --> G
    G --> J
    J --> L
```

- All memory and CPU register values are in hexadecimal.
- Data flow is shown via arrows from memory to CPU registers and vice versa.
- Step 4 explicitly shows the arithmetic operation `3 + 2 = 5` resulting in AC being updated to `0005`.
- Step 6 shows the result `0005` written back to memory location `941`.

</details>


Q 3. Consider two microprocessors having 8- and 16-bit-wide external data buses, respectively. The two processors are identical otherwise and their bus cycles take just as long.

a. Suppose all instructions and operands are two bytes long. By what factor do the maximum data transfer rates differ?

b. Repeat assuming that half of the operands and instructions are one byte long.

Q 4. Consider a hypothetical microprocessor generating a 16-bit address (for example, assume that the program counter and the address registers are 16 bits wide) and having a 16-bit data bus.

a. What is the maximum memory address space that the processor can access directly if it is connected to a "16-bit memory"?

b. What is the maximum memory address space that the processor can access directly if it is connected to an "8-bit memory"?

c. What architectural features will allow this microprocessor to access a separate "I/O space"?

d. If an input and an output instruction can specify an 8-bit I/O port number, how many 8-bit I/O ports can the microprocessor support? How many 16-bit I/O ports? Explain.

Q 6. What is the interplay between the performance and the multiple bus hierarchies?

Computer Architecture


Scanned by CamScanner

<!-- page 3 -->

Figure 3.5 Example of Program Execution (contents of memory and registers in hexadecimal)


![Diagram showing memory and CPU registers at Steps 1 through 6 of program execution, with hexadecimal values for memory locations 300-302, 940-941 and CPU registers PC, AC, IR, and their changes across steps](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Step 1
        A1[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        B1[CPU registers: PC=300, AC=, IR=1940]
        A1 --> B1
    end

    subgraph Step 2
        A2[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        B2[CPU registers: PC=301, AC=0003, IR=1940]
        A2 --> B2
    end

    subgraph Step 3
        A3[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        B3[CPU registers: PC=301, AC=0003, IR=5941]
        A3 --> B3
    end

    subgraph Step 4
        A4[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        B4[CPU registers: PC=302, AC=0005, IR=5941]
        A4 --> B4
        B4 -->|3 + 2 = 5| B4
    end

    subgraph Step 5
        A5[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0002]
        B5[CPU registers: PC=302, AC=0005, IR=2941]
        A5 --> B5
    end

    subgraph Step 6
        A6[Memory: 300=1940, 301=5941, 302=2941, 940=0003, 941=0005]
        B6[CPU registers: PC=303, AC=0005, IR=2941]
        B6 --> A6
    end

    A1 --> A2
    A2 --> A3
    A3 --> A4
    A4 --> A5
    A5 --> A6
```

- All memory and CPU register values are in hexadecimal.
- The diagram shows a sequence of 6 steps in CPU instruction execution, including fetching, decoding, and arithmetic operations.
- Step 4 explicitly shows the addition `3 + 2 = 5` performed in the AC register.

</details>


Q 3. Consider two microprocessors having 8- and 16-bit-wide external data buses, respectively. The two processors are identical otherwise and their bus cycles take just as long.

a. Suppose all instructions and operands are two bytes long. By what factor do the maximum data transfer rates differ?

b. Repeat assuming that half of the operands and instructions are one byte long.

Q 4. Consider a hypothetical microprocessor generating a 16-bit address (for example, assume that the program counter and the address registers are 16 bits wide) and having a 16-bit data bus.

a. What is the maximum memory address space that the processor can access directly if it is connected to a "16-bit memory"?

b. What is the maximum memory address space that the processor can access directly if it is connected to an "8-bit memory"?

c. What architectural features will allow this microprocessor to access a separate "I/O space"?

d. If an input and an output instruction can specify an 8-bit I/O port number, how many 8-bit I/O ports can the microprocessor support? How many 16-bit I/O ports? Explain.

Q 6. What is the interplay between the performance and the multiple bus hierarchies?

Computer Architecture


Scanned by CamScanner
