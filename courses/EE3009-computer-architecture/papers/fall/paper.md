# fall

National University  
of Computer & Emerging Sciences Peshawar Campus  

---

**Program:** BS (CS)  
**Semester:** Fall – 2020  
**Time Allowed:** 2:00 hour  
**Course:** Computer Architecture  
**Examination:** Finals  
**Total Marks:** 90  
**Weightage:** 50  
**Date:** Jan 2021  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions.

---

**Question 1.** Consider the following program segment. Here R1, R2 and R3 are the general purpose registers.

| Instruction         | Operation             | Instruction size (no. of words) |
|---------------------|-----------------------|----------------------------------|
| MOV R1, (3000)      | R1 ← m[3000]          | 2                                |
| LOOP: MOV R2, (R3)  | R2 ← M[R3]            | 1                                |
| ADD R2, R1          | R2 ← R1 + R2          | 1                                |
| MOV (R3), R2        | M[R3] ← R2            | 1                                |
| INC R3              | R3 ← R3 + 1           | 1                                |
| DEC R1              | R1 ← R1 – 1           | 1                                |
| BNZ LOOP            | Branch on not zero    | 2                                |
| HALT                | Stop                  | 1                                |

Assume that the content of memory [m] location 3000 is 10 and the content of the register R3 is 2000. The content of each of the memory locations from 2000 to 2010 is 100. The program is loaded from the memory location 1000. All the numbers are in decimal. Assume that the memory is word addressable. The number of memory references for accessing the data in executing the program completely is?

---

**Question 2.** Let the address stored in the program counter be designated by the symbol X1. The instruction stored in X1 has an address part (operand reference) X2. The operand needed to execute the instruction is stored in the memory word with address X3. An index register contains the value X4. What is the relationship between these various quantities if the addressing mode of the instruction is (a) direct; (b) indirect; (c) PC relative; (d) indexed?

---

**Question 3.** Assume a stack-oriented processor that includes the stack operations PUSH and POP. Arithmetic operations automatically involve the top one or two stack elements. Begin with an empty stack. What stack elements remain after the following instructions are executed?

PUSH 4 PUSH 7 PUSH 8 ADD PUSH 10 SUB MUL

---

**Question 4.** Consider a hypothetical processor with an instruction of type LW R1, 20(R2), which during execution reads a 32-bit word from memory and stores it in a 32-bit register R1. The effective address of the memory location is obtained by the addition of a constant 20 and the contents of register R2. Which of the following best reflects the addressing mode implemented by this instruction for operand in memory?

---

**Question 5.** Consider a pipelined processor with the following four stages:  
IF: Instruction Fetch  
ID: Instruction Decode and Operand Fetch  
EX: Execute  
WB: Write Back  

Computer Architecture

<!-- page 2 -->

WB: Write Back

The IF, ID and WB stages take one clock cycle each to complete the operation. The number of clock cycles for the EX stage depends on the instruction. The ADD and SUB instructions need 1 clock cycle and the MUL instruction needs 3 clock cycles in the EX stage. Operand forwarding is used in the pipelined processor. What is the number of clock cycles taken to complete the following sequence of instructions and why?

ADD R2, R1, R0 R2

Question 6. Consider a 6-stage instruction pipeline, where all stages are perfectly balanced. Assume that there is no cycle-time overhead of pipelining. When an application is executing on this 6-stage pipeline, the speedup achieved with respect to non-pipelined execution if 25% of the instructions incur 2 pipeline stall cycles is?

Question 7. -- What is the total speed up? When memory operations currently take 30% of execution time.

- A new widget called a “cache” speeds up 80% of memory operations by a factor of 4
- A second new widget called a “L2 cache” speeds up 1/2 the remaining 20% by a factor of 2.

Question 8. A benchmark program is run on a 40 MHz processor. The executed program consists of 100,000 instruction executions, with the following instruction mix and clock cycle count:

| Instruction Type       | Instruction Count | Cycles per Instruction |
|------------------------|-------------------|------------------------|
| Integer arithmetic     | 45000             | 1                      |
| Data transfer          | 32000             | 2                      |
| Floating point         | 15000             | 2                      |
| Control transfer       | 8000              | 2                      |

Determine the effective CPI rate.

Question 9. Illustrate a figure as an example in which devices A and B are arbitrating for the bus and the following sequence occurs:

(a) At some point prior to the start of clock 1, A has asserted its REQ signal. The arbiter samples this signal at the beginning of clock cycle 1.

(b) During clock cycle 1, B requests use of the bus by asserting its REQ signal.

(c) At the same time, the arbiter asserts GNT-A to grant bus access to A.

(d) Bus master A samples GNT-A at the beginning of clock 2 and learns that it has been granted bus access. It also finds IRDY and TRDY deasserted, indicating that the bus is idle. Accordingly, it asserts FRAME and places the address information on the address bus and the command on the C/BE bus (not shown). It also continues to assert REQ-A, because it has a second transaction to perform after this one.

(e) The bus arbiter samples all REQ lines at the beginning of clock 3 and makes an arbitration decision to grant the bus to B for the next transaction. It then asserts GNT-B and deasserts GNT-A. B will not be able to use the bus until it returns to an idle state.

(f) A deasserts FRAME to indicate that the last (and only) data transfer is in progress. It puts the data on the data bus and signals the target with IRDY. The target reads the data at the beginning of the next clock cycle.

(g) At the beginning of clock 5, B finds IRDY and FRAME deasserted and so is able to take control of the bus by asserting FRAME. It also deasserts its REQ line, because it only wants to perform one transaction.

Computer Architecture
