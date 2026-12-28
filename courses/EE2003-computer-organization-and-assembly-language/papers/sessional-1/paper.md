# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:**  
**Semester:** Fall-2018  
**Time Allowed:** 90 min  
**Course:** Computer Organization and Assembly Language  
**Examination:** Midterm  
**Total Marks:** 50  
**Weightage:** 30  
**Date:** 15-10-2018  
**Instructor Name:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1.  
**(a)** Describe the different stages of instruction execution cycle in detail.  
[5]  

**(b)** Write a complete program to evaluate the following expression using SAP 1 Architecture and hand assemble it in binary form in 16 byte memory. Considering data segment is starting at offset 0Ah.  
$$
10 - (2 + 3) - (4 + 5) + 11
$$  
[5]  

---

## Q2.  
**(a)** Do as directed.  

1. Comment how assembly language is more suitable for real time systems.  
[1]  

2. Differentiate between Debugger and Assembler.  
[2]  

3. Comment why IP register is a specific purpose register.  
[1]  

4. In an instruction which part is always required and why.  
[1]  

5. Calculate linear address from the given segment offset pair 0F10: 0189.  
[1]  

6. What should be the size of an address bus if a memory of 12 GB is to be handle.  
[1]  

7. How many segments of size 128 KB will be made out of 4 GB memory.  
[1]  

8. Comments why assembly language is more suitable for complex applications like OS.  
[2]  

---

## Q3.  
**(a)** Write down the effect of each instruction on the flags mentioned against them.  

| Instruction        | SF= | ZF= | CF= | OF= |
|--------------------|-----|-----|-----|-----|
| mov ax, 00FFh      |     |     |     |     |
| add al, 1          |     |     |     |     |
| sub al, 1          |     |     |     |     |
| add al, 1          |     |     |     |     |
| mov bh, 6Ch        |     |     |     |     |
| add bh, 95h        |     |     |     |     |
| mov al, -128       |     |     |     |     |
| neg al             |     |     |     |     |

[5]  

**(b)** Identify the errors in the given code and write reason of the error.  

```text
.data
    source BYTE "This is the source string", 0
    target WORD 10 DUP(0)

.code
    mov al, [source + 1]
    add al, [target + 0]
    mov cs, [target + 1]
    sub ax, [target + 3]
    mov ds, source
    mov [target], [target+8]
```

[3]  

**(c)** Differentiate between pipelined and super scalar architectures.  
[2]

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** Fall – 2019  
**Time Allowed:** 1:00 hour  
**Course:** Computer Organization and Assembly Language  
**Examination:** Sessional - I  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 24-09-2019  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1. (a) Do as directed.

1. Comment why assembly language is more suitable to code real time systems. [1]  
2. Differentiate between CISC and RISC architectures. [2]  
3. In an instruction which part is always required and why. [1]  
4. Calculate linear address in real address mode from segment offset pair 0F23:0189. [2]  
5. What should be the size of an address bus if a memory of 16 GB has to be handled. [1]  
6. How many segments of size 32 KB will be made out of 4 GB memory. [1]  
7. Comment why assembly language is more suitable for complex applications like OS. [2]  

---

## Q2. (a) Explain instruction execution cycle in detail. [5]  
(b) Differentiate between:  

1. Address and Data bus. [5]  
2. Segment, Pages and Offset.  

---

## Q3. (a) Write a complete program in protected mode to evaluate given expression,  
$$
2 + 3 * 4 - (6 \bmod 4 - 3)
$$  
(5)  

(b) Write a complete program to evaluate the following expression using SAP I Architecture and hand assemble it in 16 byte memory.  
$$
A - (F + 3) - (2 + 5) + C
$$  
(5)  

---

Paper Name  
Page 1 of

<!-- page 3 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

Program:  
Semester: Fall-2021  
Time Allowed: 1 hour  
Course: EE2003 Computer Organization & Assembly Language  
Roll No  
Examination: Sessional-I  
Total Marks: 50 Weightage: 15  
Date: October 23rd, 2021  
Instructor: Ms Safia Fatima  

---

**NOTE:** Attempt all questions.

---

## NO ANSWER SHEET REQUIRED

---

### Question No. 1

1. Consider CPU have done its computation and wants to write the result on RAM. Explain how this can be achieved?  

   [Marks: 3]

2. What are caches? What is the purpose of it? The architecture we have discussed in class “Intel Core i7 Processor”, had multiple caches. why?  

   [Marks: 3]

3. What is a flag? What is its purpose? Give an example of sign and overflow flag. Which instruction affects them? Name any two.  

   [Marks: 3]

<!-- page 4 -->

4. Differentiate between a physical address and a logical address? How a physical address is computed? Explain your answer with an example and a diagram. Do mention the assumed values of CS and DS registers.

[Marks: 5]

The physical address is the actual address where the data is stored and the logical address is the address (of the segment).  
Take the segment.  
Add zero at the LSB.  
Then add logical address with it.

CS: 0700  
DS: 0800  

CS: 07000  
     3000  
     0A000  

DS: 08000  
     2000  
     0A000  

logical  
Address → 1DEF0  
           01100  
           → 1EFF0  
           ↓  
Physical  
Address  


![Diagram showing logical address computation with CS, DS, and physical address derivation](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Logical Address] -->|IDEF0\n01100| B[Physical Address]
    B --> C[IEFF0]
    C --> D[DS]
    D --> E[CS]
    E --> F[↑]
    F --> G[Person icon]
```

- The diagram illustrates the conversion from a logical address (IDEF0 with offset 01100) to a physical address (IEFF0).
- DS and CS are labeled as segment registers, with an arrow pointing upward from CS to a person icon, suggesting a stack or memory access context.
- The right side shows a vertical memory block with a person icon and an upward arrow, likely representing stack growth or memory access direction.

</details>


Question 2

1. Consider the following data in RAM (intel architecture). After the execution of the instruction, what will be the value in AX register? Justify your answer.

| 011C |       |       |       |       |
|------|-------|-------|-------|-------|
| ...  |       |       |       |       |
| ...  | 86    | 89    | A3    | BB    |
| ...  | B6    | 00    | 43    | 54    |
| 010D | 0A    | 00    | 30    | 45    |
| 0108 | BB    | 14    | 02    | FA    |
| 0104 | 05    | 00    | 1E    | 00    |
| 0100 | B8    | 0A    | 00    | 90    |

mov ax, 10  
AX = 0A00  

Justification: The value will be 000A but it will be written in the form of 0A00 due to the concept of little endian.

mov ax, [num1]  
AX = 05 00  

Justification: num1 is a label and there are square brackets so we will get the value of num1 and that is 0005/0500.  

Assume num1 is referring to address 0104  

[Marks: 2]

<!-- page 5 -->

mov ah, [num1+2]  
AX= 0 | E

[ Marks: 2 ]

Justification: ah register contains 8 bit and when we add +2 with num1 we get address of 0106 and the value on this address is 1E.

2. Consider the following data for the next several questions:

Val1: dw 5  
val2: dw 8  
val3: dw 10  
val4: dw 15  

a. Write an instruction that increments val1.  
[ Marks: 2 ]

b. Write an instruction that subtracts val3 from ax.  
[ Marks: 2 ]

c. Write one or more instructions that subtract val4 from val2.  
[ Marks: 3 ]

d. If val2 is incremented by 1 using the ADD instruction, and then compared with val3, what will be the values of the Carry, Sign flags and Zero flag?  
[ Marks: 3 ]

e. Implement the following expression in assembly language: AX = (-val2 + BX) - val4. [Marks: 4]

<!-- page 6 -->

Question 3:  

a. Consider the following data 5, 10, 8, 6, 11, 20. Use a loop to iterate over all the data and if the values are less than 12 then add the values in the variable named “less” else add the values in the variable named “greater”. You are required to write assembly language code for this. [Marks: 10]  

```text
jmp start
data: dw 5, 10, 8, 6, 11, 20
greater: dw 0
less: dw 0
[org 0x100]

start:
    mov ax, [data]
    mov dx, 12
    cmp ax, dx
    jbe greater
    add cx, ax

greater:
    add bx, ax

mov ax, 0x4C00
int 0x21
```

<!-- page 7 -->

b. Convert the following code in assembly language

```text
a=0
b=200
c=30

while (a != b)
{
    if(a < 100)
    {
        a = c + 10
    }
    elseif (a == 100)
    {
        break;
    }
    else
    {
        a += 10
    }
}
```

[Marks: 6]
