# 2026-fall

Peshawar Campus

**Comp. Org. and Assembly Language (EE2003)**  
**Sessional-I Exam**

**Date:** September 22, 2026  
**Total Time (Hrs):** 1  
**Course Instructor(s)**  
Dr. M. Usman Abbasi | Dr. Maqsood M. Khan |  
Engr. M Usman Malik  
**Total Marks:** 35  
**Total Questions:** 4  

Roll No  
Section  
Student Signature  

Attempt all the questions. Please read the instructions given at the end of Page-2 carefully.

---

**Question # 01:**  
[CLO 2; Marks: 6+2+2]  

a) Calculate the 20-bit physical address generated for each of the following segment pairs. (6 marks)  
i. 2500H : 0080H  
ii. 1B40H : 0A20H  
iii. 3200H : 1200H  

b) Determine whether the logical addresses 2500H:0030H and 2501H:0020H refer to the same physical memory location. Show the calculations to justify your answer.  

c) Explain why the starting address of a segment in the 8088 must always be aligned to a 16-byte boundary (paragraph boundary). Mathematical answer is required over here.  

---

**Question # 02:**  
[CLO 1; Marks: 2+1+1+1]  

A memory chip has a capacity of 512 MB, and each memory location stores 16 bits. Calculate:  

(a) The number of memory locations.  

(b) The organization of the memory chip.  

(c) The number of address pins required.  

(d) The number of data pins required.  

---

**Question # 03:**  
[CLO 3; Marks: 10]  

Give the address and byte stored at every location from 0110 onward, then determine the final contents of AX, BX, and the bytes written by `mov [num1+6], bx`.  

```text
[org 0x100]
mov al, [num1+1]
mov ah, [num1+4]
mov bx, [num1+1]
add bx, ax
mov [num1+6], bx
mov ax, 0x4c00
int 0x21
num1: dw 0x1234
      db 0x56
      dw 0x789A
      db 0xBC
```

Fall 2026  
Department of Computer Science

<!-- page 2 -->

# National University of Computer and Emerging Sciences
## Peshawar Campus

---

### Question # 04:
Determine the final values of the registers and memory locations after execution.

```text
org 0x0100
mov ax, [num1]
mov bx, [num1+2]
add ax, bx
mov bx, [num1+4]
add ax, bx
mov [num1+6], ax
mov bx, num1
add bx, 6
mov ax, [bx]
add ax, [num2]
mov [num2+2], ax
mov ax, 0x4c00
int 0x21

num1: dw 0x0100, 0x0200, 0x0300, 0
num2: dw 0x0050, 0
```

**Calculate:**

(a) Calculate value of AX before the termination instruction.

(b) Calculate value of BX before the termination instruction.

(c) Show value at NUM1+6 (word at this location. Not byte).

---

### CLO Statements:

**CLO 1:** Demonstrate the basic concepts of computer organization including CPU, memories, and Input/output and explain their purposes and interactions.

**CLO 2:** Describe the working of important x86/88 assembly primitives, including arithmetic, branching, bit manipulation, addressing modes and interrupt handling.

**CLO 3:** Apply the knowledge of Intel x86/88 architecture to develop moderately complex and well-modularized assembly programs.

---

### Important Instructions:
You have to strictly organize your answer sheet as given below. Marks will be deducted if these instructions are not followed. The remaining pages may be used for the rough work.

- Question 1: Pages 2-3 of your answer sheet
- Question 2: Page 4 of your answer sheet
- Question 3: Page 5 of your answer sheet
- Question 4: Page 6 of your answer sheet

```text
[Scanned with CamScanner]
```

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

[Marks: 5]

**Question 3:**  
Trace the following program and complete the given Table 1.

```text
[org 0x0100]
mov al, 0x86
mov bl, 0x4F
shl bl, 1
and al, bl
or al, 0x08
xor al, 0xF0
not al
and al, 0x7F
test al, 0x0F
mov ax, 0x4c00
int 0x21
```

| Instruction        | Binary result in destination Register | Hex Value | ZF |
|--------------------|--------------------------------------|-----------|----|
| shl bl, 1          |                                      |           |    |
| and al, bl         |                                      |           |    |
| or al, 0x08        |                                      |           |    |
| xor al, 0xF0       |                                      |           |    |
| not al             |                                      |           |    |
| and al, 0x7F       |                                      |           |    |
| test al, 0x0F      |                                      |           |    |

Table 1

**Question 4:**  

[Marks: 10]  
A computer network uses an 8088 microprocessor to encrypt an 8-bit data packet before transmission. The sender receives the data 5AH and uses an encryption key 3CH to encrypt it using XOR. Before transmission, the sender must set Bit 7 to indicate that the packet is encrypted and clear Bit 0 to indicate that the packet is ready for transmission. At the receiving end, the receiver first checks Bit 7 using the TEST instruction. If the packet is encrypted, it clears Bit 7, decrypts the data using the same XOR key, and finally uses the NOT instruction to generate the complemented version of the original data. Develop an 8088 Assembly Language program to perform all the above operations.

**Important Instructions:** You have to strictly organize your answer sheet as given below. Marks will be deducted if these instructions are not followed. The remaining pages may be used for the rough work.

Question 1: Page 2 & 3 of your answer sheet  

Question 2: Page 4 & 5 of your answer sheet  

Question 3: Page 6 of your answer sheet  

Question 4: Page 7 of your answer sheet  

Fall 2026  
Department of CS/SE/AI

<!-- page 4 -->

National University of Computer and Information Technology  
Peshawar Campus  

**Comp. Org. and Assembly Language (EE2003)**  
**Sessional-II Exam**  

Date: 31st Oct 2026  
Course Instructor(s)  
Dr. Maqsood M. Khan | Engr. M Usman Malik |  
Dr. M. Usman Abbasi  

Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 4  


Do not write below this line. Attempt all the questions. Please read the instructions given at the end of Page-2 carefully.  

---

**CLO 3: Apply the knowledge of Intel x86/88 architecture to develop moderately complex and well-modularized assembly programs**

---

**Question 1:**  

[Marks: 5]  
You are developing a software program for a digital weighing system where two 16-bit values represent the measured weight and a calibration factor. Two 16-bit numbers are stored in memory locations NUM1 and NUM2. Write a complete assembly program that includes a subroutine named `multiply16` to multiply these two values and store the 32-bit product in a memory location named RESULT. The main program must pass NUM1 through BX and NUM2 through CX as parameters before calling the subroutine using the CALL instruction. The subroutine `multiply16` must perform the multiplication using shift and TEST operations, store the result in RESULT, and return using RET.

---

**Question 2:**  

[Marks: 10]  
The following program is supposed to count how many bits are set to 1 in AL = 0xB5. It checks each bit using a mask, counts the 1-bits, and stops after checking all 8 bits.  
a) Identify ALL logical errors if any in this program. Name each one and explain why it is wrong.  
b) Rewrite the fully corrected program by placing the bit-counting logic inside a subroutine named `countbits`.

```text
[org 0x0100]
mov al, 0xB5
mov bl, 0
mov cl, 8
mov bh, 01h
checkbit:
    and al, bh
    jz skip
    inc bl
skip:
    shl bh, 1
    dec cl
    jz checkbit
mov ax, 0x4c00
int 0x21
```

---

Fall 2026 Department of Computer Science/Software Engineering/Artificial Intelligence

<!-- page 5 -->

write an assembly language program that performs this operation within the original memory area.

Q3:  
[10 Marks]  
An examination system stores the marks of 12 students in memory. The system must analyze the results and determine:  

- The highest mark.  
- The number of students who passed.  
- The number of students who failed.  

Requirements:  
A student passes when the mark is 50 or higher.  
Marks of students: 14,53,82,27,10,65,51,73,92,20.  
Use AL to store highest marks.  
Use BL to store the total number of passing students.  
Use DL to store the total number of failed students.

Fall 2026  
Department of Computer Science
