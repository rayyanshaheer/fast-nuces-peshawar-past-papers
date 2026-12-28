# 2026

National University of Computer and Information Technology  
Peshawar Campus  

**Comp. Org. and Assembly Language (EE2003)**  
**Sessional-II Exam**  

Date: 31st Oct 2026  
Course Instructor(s)  
Dr. Maqsood M. Khan | Engr. M Usman Malik | Dr. M. Usman Abbasi  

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
