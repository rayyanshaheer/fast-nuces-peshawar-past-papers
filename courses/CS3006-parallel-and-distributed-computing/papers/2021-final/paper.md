# 2021-final

**Paper Name: Parallel & Distributed Computing**

---

**Question 5.** Assume the use of a four-stage pipeline: fetch, decode/issue, execute, write back. Assume that all pipeline stages take one clock cycle except for the execute stage. For simple integer arithmetic and logical instructions, the execute stage takes one cycle, but for a LOAD from memory, five cycles are consumed in the execute stage. If we have a simple scalar pipeline but allow out-of-order execution, we can construct the following table for the execution of the first seven instructions:

| Instruction | Fetch | Decode | Execute | Writeback |
|-------------|-------|--------|---------|-----------|
| 0 ADD r3, r1, r2 | 0 | 1 | 2 | 3 |
| 1 LOAD r6, [r3] | 1 | 2 | 4 | 9 |
| 2 AND r7, r5, 3 | 2 | 3 | 5 | 10 |
| 3 ADD r1, r6, r0 | 3 | 4 | 11 | 12 |
| 4 SRL r7, r0, 8 | 4 | 5 | 12 | 13 |
| 5 OR r2, r4, r7 | 5 | 6 | 14 | 15 |
| 6 SUB r5, r3, r4 | 6 | 7 | 15 | 16 |

The entries under the four pipeline stages indicate the clock cycle at which each instruction begins each phase. In this program, the second ADD instruction (instruction 3) depends on the LOAD instruction (instruction 1) for one of its operands, r6. Because the LOAD instruction takes five clock cycles, and the issue logic encounters the dependent ADD instruction after two clocks, the issue logic must delay the ADD instruction for three clock cycles. With an out-of-order capability, the processor can stall instruction 3 at clock cycle 4, and then move on to issue the following three independent instructions, which enter execution at clocks 6, 8, and 9. The LOAD finishes execution at clock 9, and so the dependent ADD can be launched into execution on clock 10. Complete the preceding table assuming no out-of-order capability. What are the savings using the capability?

---

**Question 6.** Under what scenario can two threads be assigned the same token in the bakery algorithm? How can this issue be resolved?

---

**Question 7.** You must have heard about the problem where two threads have to print out PING and PONG one after each other. How can this be done using the techniques you have studied (code also).

---

**Question 8.** Write the Peterson’s solution code for process synchronization?
