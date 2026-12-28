# 2018-fall

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:** _________________________  
**Program:** BS (CS)  
**Semester:** Fall – 2015  
**Time Allowed:** 3:00 hour  
**Course:** Computer Architecture  

**Examination:** Midterm II  
**Total Marks:** 100   **Weightage:** 40  
**Date:** December 2015  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions. All questions carry equal marks.

---

## Question 1. Design a Pentium 4 processor Block Diagram?



---

## Question 2. Consider an instruction pipeline with five stages without any branch prediction: Fetch Instruction (FI), Decode Instruction (DI), Fetch Operand (FO), Execute Instruction (EI) and Write Operand (WO). The stage delays for FI, DI, FO, EI and WO are 5 ns, 7 ns, 10 ns, 8 ns and 6 ns, respectively. There are intermediate storage buffers after each stage and the delay of each buffer is 1 ns. A program consisting of 12 instructions I1, I2, I3 ... I12 is executed in this pipelined processor. Instruction I4 is the only branch instruction and its branch target is I9. If the branch is taken during the execution of this program, the time (in ns) needed to complete the execution of the program is?

---

## Question 3. Register renaming is done in pipelined processors  
(A) as an alternative to register allocation at compile time  

(B) for efficient access to function parameters and local variables  

(C) to handle certain kinds of hazards  

(D) as part of address translation  

Support your answer with thorough argument.

---

## Question 4. A computer has a 256 KByte, 4-way set associative, write back data cache with block size of 32 Bytes. The processor sends 32 bit addresses to the cache controller. Each cache tag directory entry contains, in addition to address tag, 2 valid bits, 1 modified bit and 1 replacement bit. The number of bits in the tag field of an address is?

---

## Question 5. Assume the use of a four-stage pipeline: fetch, decode/issue, execute, write back. Assume that all pipeline stages take one clock cycle except for the execute stage. For simple integer arithmetic and logical instructions, the execute stage takes one cycle, but for a LOAD from memory, five cycles are consumed in the execute stage. If we have a simple scalar pipeline but allow out-of-order execution, we can construct the following table for the execution of the first seven instructions:

| Instruction         | Fetch | Decode | Execute | Writeback |
|---------------------|-------|--------|---------|-----------|
| 0 ADD r3, r1, r2    | 0     | 1      | 2       | 3         |
| 1 LOAD r6, [r3]     | 1     | 2      | 4       | 9         |
| 2 AND r7, r5, 3     | 2     | 3      | 5       | 10        |
| 3 ADD r1, r6, r0    | 3     | 4      | 11      | 12        |
| 4 SRL r7, r0, 8     | 4     | 5      | 12      | 13        |
| 5 OR r2, r4, r7     | 5     | 6      | 14      | 15        |
| 6 SUB r5, r3, r4    | 6     | 7      | 15      | 16        |
| 7 ADD r0, r1, 10    | 7     | 8      | 16      | 17        |
| 8 LOAD r6, [r5]     | 8     | 9      | 20      | 25        |
| 9 SUB r2, r1, r6    | 9     | 10     | 21      | 26        |
| 10 AND r3, r7, 15   | 10    | 11     | 22      | 27        |

---

Computer Architecture  

Scanned by CamScanner
