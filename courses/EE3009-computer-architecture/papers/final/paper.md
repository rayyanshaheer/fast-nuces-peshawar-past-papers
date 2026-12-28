# final

Question 3. While browsing at Billy Bob’s computer store, you overhear a customer asking Billy Bob what is the fastest computer in the store that he can buy. Billy Bob replies, “You’re looking at our Macintoshes. The fastest Mac we have runs at a clock speed of 1.2 gigahertz. If you really want the fastest machine, you should buy our 2.4-gigahertz Intel Pentium IV instead.” Is Billy Bob correct? What would you say to help this customer?

Question 4. Consider a hypothetical 32-bit microprocessor having 32-bit instructions composed of two fields: the first byte contains the opcode and the remainder the immediate operand or an operand address.

a. What is the maximum directly addressable memory capacity (in bytes)?

b. Discuss the impact on the system speed if the microprocessor bus has

   a. 32-bit local address bus and a 16-bit local data bus, or

   b. 16-bit local address bus and a 16-bit local data bus.

c. How many bits are needed for the program counter and the instruction register?

Question 5. Consider a hypothetical microprocessor generating a 16-bit address (for example, assume that the program counter and the address registers are 16 bits wide) and having a 16-bit data bus.

a. What is the maximum memory address space that the processor can access directly if it is connected to a “16-bit memory”?

b. What is the maximum memory address space that the processor can access directly if it is connected to an “8-bit memory”?

c. What architectural features will allow this microprocessor to access a separate “I/O space”?

d. If an input and an output instruction can specify an 8-bit I/O port number, how many 8-bit I/O ports can the microprocessor support? How many 16-bit I/O ports? Explain.

Question 6. Consider a 32-bit microprocessor, with a 16-bit external data bus, driven by an 8-MHz input clock. Assume that this microprocessor has a bus cycle whose minimum duration equals four input clock

Computer Architecture

<!-- page 2 -->

Question 9. How many times does the processor need to refer to memory when it fetches and executes an indirect-address-mode instruction if the instruction is (a) a computation requiring a single operand; (b) a branch?

Question 10. The IBM 370 does not provide indirect addressing. Assume that the address of an operand is in main memory. How would you access the operand?

Question 11. Assume the use of a four-stage pipeline: fetch, decode/issue, execute, write back. Assume that all pipeline stages take one clock cycle except for the execute stage. For simple integer arithmetic and logical instructions, the execute stage takes one cycle, but for a LOAD from memory, five cycles are consumed in the execute stage. If we have a simple scalar pipeline but allow out-of-order execution, we can construct the following table for the execution of the first seven instructions:

| Instruction | Fetch | Decode | Execute | Writeback |
|-------------|-------|--------|---------|-----------|
| 0 ADD r3, r1, r2 | 0 | 1 | 2 | 3 |
| 1 LOAD r6, [r3] | 1 | 2 | 4 | 9 |
| 2 AND r7, r5, 3 | 2 | 3 | 5 | 10 |
| 3 ADD r1, r6, r0 | 3 | 4 | 11 | 12 |
| 4 SRL r7, r0, 8 | 4 | 5 | 12 | 13 |
| 5 OR r2, r4, r7 | 5 | 6 | 14 | 15 |
| 6 SUB r5, r3, r4 | 6 | 7 | 15 | 16 |

The entries under the four pipeline stages indicate the clock cycle at which each instruction begins each phase. In this program, the second ADD instruction (instruction 3) depends on the LOAD instruction (instruction 1) for one of its operands, r6. Because the LOAD instruction takes five clock cycles, and the issue logic encounters the dependent ADD instruction after two clocks, the issue logic must delay the ADD instruction for three clock cycles. With an out-of-order capability, the processor can stall instruction 3 at clock cycle 4, and then move on to issue the following three independent instructions, which enter execution at clocks 6, 8, and 9. The LOAD finishes execution at clock 9, and so the dependent ADD can be launched into execution on clock 10. Complete the preceding table assuming no out-of-order capability.

<!-- page 3 -->

**Time Allowed:** 3:00 hour  
**Course:** Computer Architecture  
**Examination:** Final  
**Total Marks:** 100  
**Weightage:** 50  
**Date:** December 2016  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions. All questions carry equal marks.

---

**Question 1.** Compare the processor architectures of ARM, AMD, CORE Duo and Core i7 using simple block diagram?

---

**Question 2.** Compare zero-, one-, two-, and three-address machines by writing programs to compute  
$$
X = (A + B * C) / (D - E * F)
$$  
for each of the four machines.  
The instructions available for use are as follows:

| 0Address | 1Address | 2Address | 3Address |
|----------|----------|----------|----------|
| PUSH M   | LOAD M   | MOVE(X ; Y) | MOVE(X ; Y) |
| POP M    | STORE M  | ADD(X ; X + Y) | ADD(X ; Y + Z) |
| ADD      | ADD M    | SUB(X ; X - Y) | SUB(X ; Y - Z) |
| SUB      | SUB M    | MUL(X ; X * Y) | MUL(X ; Y * Z) |
| MUL      | MUL M    | DIV(X ; X/Y) | DIV(X ; Y/Z) |
| DIV      | DIV M    |          |          |

---

**Question 3.** While browsing at Billy Bob’s computer store, you overhear a customer asking Billy Bob what is the fastest computer in the store that he can buy. Billy Bob replies, “You’re looking at our Macintoshes. The fastest Mac we have runs at a clock speed of 1.2 gigahertz. If you really want the fastest machine, you should buy our 2.4-gigahertz Intel Pentium IV instead.” Is Billy Bob correct? What would you say to help this customer?

---

**Question 4.** Consider a hypothetical 32-bit microprocessor having 32-bit instructions composed of two fields: the first byte contains the opcode and the remainder the immediate operand or an operand address.

a. What is the maximum directly addressable memory capacity (in bytes)?

b. Discuss the impact on the system speed if the microprocessor bus has  

   a. 32-bit local address bus and a 16-bit local data bus, or  

   b. 16-bit local address bus and a 16-bit local data bus.

c. How many bits are needed for the program counter and the instruction register?

<!-- page 4 -->

cycles. What is the maximum data transfer rate across the bus that this microprocessor can sustain, in bytes/s? To increase its performance, would it be better to make its external data bus 32 bits or to double the external clock frequency supplied to the microprocessor? State any other assumptions you make, and explain. Hint: Determine the number of bytes that can be transferred per bus cycle.

Question 7. Consider the following code:
```text
for (i=0; i<20; i++)
    for (j=0; j<10; j++)
        a[i] = a[i] * j
```

a. Give one example of the spatial locality in the code.  

b. Give one example of the temporal locality in the code.

Question 8. Consider a memory system that uses a 32-bit address to address at the byte level, plus a cache that uses a 64-byte line size.  

a. Assume a direct mapped cache with a tag field in the address of 20 bits. Show the address format and determine the following parameters: number of addressable units, number of blocks in main memory, number of lines in cache, size of tag.  

b. Assume an associative cache. Show the address format and determine the following parameters: number of addressable units, number of blocks in main memory, number of lines in cache, size of tag.  

c. Assume a four-way set-associative cache with a tag field in the address of 9 bits. Show the address format and determine the following parameters: number of addressable units, number of blocks in main memory, number of lines in set, number of sets in cache, number of lines in cache, size of tag.

Question 9. How many times does the processor need to refer to memory when it fetches and executes an indirect-address-mode instruction if the instruction is (a) a computation requiring a single operand; (b) a branch?

Question 10. The IBM 370 does not provide indirect addressing. Assume that the address of an operand is in main memory. How would you access the operand?

Question 11. Assume the use of a four-stage pipeline: fetch, decode/issue, execute, write back. Assume all pipeline stages take one clock cycle except for the execute stage. For simple integer arithmetic and logical operations, the execute stage takes one cycle. For multiplication, five cycles are consumed.
