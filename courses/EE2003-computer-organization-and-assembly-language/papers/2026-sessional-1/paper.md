# 2026-sessional-1

Peshawar Campus

Comp. Org. and Assembly Language (EE2003)  
Sessional-I Exam  
Date: September 22, 2026  
Total Time (Hrs): 1  
Course Instructor(s)  
Dr. M. Usman Abbasi | Dr. Maqsood M. Khan |  
Engr. M Usman Malik  
Total Marks: 35  
Total Questions: 4  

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

A memory chip has a capacity of 12 MB, and each memory location stores 16 bits. Calculate:  

(a) The number of memory locations.  

(b) The organization of the memory chip.  

(c) The number of address pins required.  

(d) The number of data pins required.  

---

**Question # 03:**  
[CLO 3; Marks: 10]  

Give the address and byte stored at every location from 0110 onward, then determine the final contents of AX, BX, and the bytes written by `mov [num1+6], bx`.  

```text
[org 0x0100]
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

---

Fall 2026  
Department of Computer Science

<!-- page 2 -->

Peshawar Campus

**Comp. Org. and Assembly Language (EE2003)**  
**Sessional-I Exam**  
**Date:** September 22, 2026  
**Total Time (Hrs):** 1  
**Course Instructor(s)**  
Dr. M. Usman Abbasi | Dr. Maqsood M. Khan | Engr. M Usman Malik  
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

---

Fall 2026  
Department of Computer Science
