# 2025-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Comp. Org. and Assembly Language (EE2003)**  
**Sessional-I Exam**  

Date: September 24, 2025  
Total Time (Hrs): 1  
Total Marks: 40  
Total Questions: 4  

Course Instructor(s)  
Dr. Maqsood M. Khan | Ms. Arshi Parvez | Dr. M. Usman Abbasi  

Roll No  
Section  
Student Signature  

Attempt all the questions. Please read the instructions given at the end of Page-2 carefully.  

---

**CLO 1: Demonstrate the basic concepts of computer organization including CPU, memories, and input/output and explain their purposes and interactions.**

**Q1:**  
a) Compute the address lines, if the memory size is 512 Megabytes and each slot is byte addressable.  
b) What will be the starting and the ending address (in Hex)?  
c) What if the number of addresses are increased by 10, how many further address lines need to be added?  

[Marks: 5+2+3]

---

**CLO 2: Describe the working of important x86/88 assembly primitives, including arithmetic, branching, bit manipulation, addressing modes and interrupt handling.**

**Q2:** Write an 8088-assembly program to multiply two numbers (num1 × num2) using repeated addition. Keep a loop where num1 is added num2 times. Use JNZ to check if loop counter is finished.  

[Marks: 10]

---

**Q3:** Consider the following code fragment for the iAPX-88 architecture:  

[Marks: 2+2+2+2+2]

```text
MOV AL, 7FH
ADD AL, 01H
SUB AL, 80H
ADD AL, 7FH
```

After the execution of this sequence, determine the status (set = 1 or cleared = 0) of the following flags:  

1. Zero Flag (ZF)  
2. Sign Flag (SF)  
3. Carry Flag (CF)  
4. Auxiliary Carry Flag (AF)  
5. Overflow Flag (OF)

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

CLO 3: Apply the knowledge of Intel x86/88 architecture to develop moderately complex and well-modularized assembly programs.

Q4: What is the value of the following after the execution of the code?
a) AX register (before the interrupt value 0x4C00 is inserted in AX).
b) Value at address location num3 (1-byte) and num3+1 (1-byte).

Instructions: The answer must be in Hex and neatly written in a square box.

```text
ORG 0x0100
MOV AX, [NUM1]
MOV BL, [NUM1+1]
MOV BH, [NUM2]
ADD BX, AX
MOV CL, [NUM2+1]
MOV AX, CX
ADD AX, BX
MOV [NUM3], AX
MOV AX, 0x4C00
INT 0x21

NUM1: DB 0x64, 0xC8, 0x96
NUM2: DW 0x0BB8, 0x0FA0
NUM3: DB 0, 0, 0, 0
```

Important Instructions: You have to strictly organize your answer sheet as given below. Marks will be deducted if these instructions are not strictly followed. The remaining pages maybe used for the rough work.

Question 1: Page 1 of your answer sheet

<!-- page 3 -->

Peshawar Campus

**Course:** Comp. Org. and Assembly Language (EE2003)  
**Date:** November 08, 2025  
**Course Instructor(s):** Dr. Maqsood M. Khan | Ms. Arshi Parvez | Dr. M. Usman Abbasi  
**Sessional-II Exam**  
**Total Time (Hrs):** 1  
**Total Marks:** 40  
**Total Questions:** 3  

---

Do not write below this line.

Attempt all the questions. Please read the instructions given at the end of Page-2 carefully.

**CLO 2:** Describe the working of important x86/88 assembly primitives, including arithmetic, branching, bit manipulation, addressing modes and interrupt handling.

---

**Question 1:**

You are working as an embedded systems developer on a microcontroller-based control unit where sensor data readings are represented as 32-bit integers. For accurate computation of total energy consumption, your program must multiply two 32-bit sensor readings and store the 64-bit result in memory.

Develop an assembly program to multiply two 32-bit numbers and store the 64-bit product in a dedicated 64-bit memory location.

**Restriction:** You just have four 32-bit General Purpose Registers (GPRs) in the architecture and their names are eax, ebx, ecx and edx.

[Marks: 10]

---

**Question 2:**

Write a subroutine `ProcessTwosComplement` that takes a 16-bit value as parameters passed via the stack. The subroutine should check whether the number is even or odd and then call the appropriate helper routine.

1. `HandleEvenNumber`: Takes the parameter via the stack, toggle the upper byte of the number, and pushes the result onto the stack.
2. `HandleOddNumber`: Takes the parameter via the stack, toggle the lower byte of the number, and pushes the result onto the stack.
3. `ProcessTwosComplement` should:
   I. Call the helper routine `HandleEvenNumber` if the number is even or `HandleOddNumber` if the number is odd.
   II. Takes the 2’s complement of the processed parameter.

---

Fall 2025  
Department of CS/SE/AI

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Requirements:  

1. ProcessTwosComplement should use local variable to store intermediate result for the HandleOddNumber / HandleEvenNumber.  
2. Draw the stack to properly demonstrate the memory manipulation.  
3. Use BP to access the parameters and follow proper register-saving conventions.  
4. Clear all parameters and temporary values from the stack before returning.  

[Marks:20]  

Question 3:  
Write an assembly program to find the second largest number in the array given below.  
array: 70, 13, 19, 89, 15, 45, 77, 60, 2, 96  

[Marks:10]  

Important Instructions: You have to strictly organize your answer sheet as given below. Marks will be deducted if these instructions are not followed. The remaining pages maybe used for the rough work.  

Question 1: Pages 2-3 of your answer sheet  

Question 2: Pages 4-5 of your answer sheet  

Question 3: Page 6 of your answer sheet  

Fall 2025  
Department of CS/SE/AI
