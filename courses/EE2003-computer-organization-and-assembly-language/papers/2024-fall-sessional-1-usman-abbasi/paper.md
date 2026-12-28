# 2024-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

Comp. Org. and Assembly  
Language (EE2003)  
Sessional-I Exam  

Date: September 24, 2024  
Total Time (Hrs): 1  
Total Marks: 41  
Course Instructor(s): Dr. M. Usman Abbasi  
Total Questions: 4  


Roll No  
Section  
Student Signature  

Attempt all the questions. Please read the instructions given at the end of Page 2 carefully.  

---

**CLO 1: Acquire the basic knowledge of computer organization, computer architecture and assembly language.**

**Q1:**

a) If the size of the memory is 32MB, where each memory unit (memory slot) is of two-bytes (word), how many address lines are required to address/traverse the whole memory?  
[5 marks]

b) If the memory is equally divided into segments. One of the segments has a range of 0xFDD0 0000 to FDEF FFFE:  

- What is the size of each segment?  
- What is the last address of the segment?  
- If the base address of the memory is 0xFFFF FFFF, how much is the memory?  
[5 marks]

---

**CLO 2: Understand the concepts of basic computer organization, architecture, and assembly language techniques**

**Q2:**

a) Draw a byte-wise memory of opcodes only for the .lst given in Table 1. Your table on the answer sheet should look like Table 2.  
[10 marks]

b) What is the total size of the memory consumed by the whole code?  
[5 marks]

---

**Table 1**

|  |  |  |
|---|---|---|
| 1 | 00000000 | [org 0x0100] |
| 2 | 00000000 | A1[1900] mov ax, [num1] |
| 3 | 00000003 | A3[1800] mov [result], ax |
| 4 | 00000006 | A1[1800] mov ax, [num1] |
| 5 | 00000009 | 0106[1E00] add [result], ax |
| 6 | 0000000D | A1[1D00] mov ax, [num1 + 4] |
| 7 | 00000010 | 0106[1E00] add [result], ax |
| 8 | 00000014 | B8004C mov ax, 0x4c00 |
| 9 | 00000017 | CD21 int 0x21 |
| 10 | 00000019 | 0500A000F000 num1: dw 5, 10, 15 |
| 11 | 0000001F | 0000 result: dw 0 |

---

**Table 2**

| Address | Byte 0 | Byte 1 | Byte 2 | Byte 3 | ... |
|---------|--------|--------|--------|--------|-----|
| 0x0100  |        |        |        |        |     |
| 0x0101  |        |        |        |        |     |
| ...     |        |        |        |        |     |

---

Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Fall 2024  
Department of Computer Science  

---

**Important Instructions:** You have to strictly organize your answer sheet as given below. Marks will be deducted if these instructions are not followed. The remaining pages may be used for the rough work.  
- Question 1: Page 1 of your answer sheet  
- Question 2: Page 2 of your answer sheet  
- Question 3: Page 3 of your answer sheet  
- Question 4: Page 4 of your answer sheet  

---

**CLO 2: Understand the concepts of basic computer organization, architecture, and assembly language techniques**

**Q3: Give the value of the zero flag, the carry flag, the auxiliary carry flag and parity flag after each of the following instructions if AX is initialized with 0x1254 and BX is initialized with 0x0FEF.**

a. `add ax, 0xEDAB`  

b. `add ax, bx`  

c. `add bx, 0xF001`  

[0.5 * 12 marks]

---

**Q4: Develop a program to add ten numbers using register + offset addressing.**  
[10 marks]

---

**Table 2: Example table**

| Memory Address in Hex | Memory Content (Opcode) |
|-----------------------|-------------------------|
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| 0x XXXX               | 0x XXXX                 |
| ...                   | ...                     |
