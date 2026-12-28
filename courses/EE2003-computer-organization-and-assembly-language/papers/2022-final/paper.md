# 2022-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** Coal (BCS-3 ABCD)  
**Semester:** Fall-2021  
**Time Allowed:** 3 hour  
**Course:** EE2003 Computer Organization & Assembly Language  
**Examination:** Final  
**Total Marks:** 50 Weightage: 40  
**Date:** January 15th, 2022  
**Instructor:** Ms Safia Fatima  

---

**NOTE:** Attempt all questions.

---

## NO ANSWER SHEET REQUIRED

---

### Question No 1.  
[Marks: 3+3+3+5+3+4+2+2 = 25]

#### A. What will be the final value of EAX, ECX, and EBX?

```text
mov eax, 0
mov ecx, 5
mov ebx, 100
L1:
    mov eax, 1
    mov edx, ecx
    mov ecx, 2
L2:
    add eax, 2
    sub ebx, eax
loop L2
mov ecx, edx
loop L1
```

---

#### B. Define platform independence with an example  
[Marks: 03]

<!-- page 2 -->

C. What is pipelining? When discussing Complex Instruction Set Computer (CISC) Architecture, what problem might occur? Explain the problem using scenario.  

[Marks: 3]

Pipelining is the concept of instruction to be executed by the processor. Problem might occur in CISC architecture is blockage. Blockage occur when one instruction take more time then one cycle and due to which after coming instructions might get stuck. For example there are 3 instructions I1, I2, I3. Let say I1 is executed but when I2 come to the processor it take more time then I1 and due to which I3 has wait for it which will waste the time of CPU as CPU is very fast.

D. Differentiate between Complex Instruction Set Computer (CISC) Architecture and Reduce Instruction Set Computer (RISC) Architecture  

[Marks: 5]

| Complex Instruction Set Computer (CISC) | Reduce Instruction Set Computer (RISC) |
| --- | --- |
| Built-in instructions | Write instruction |
| Easy to write code in it | Difficult to write code in it |
| Complex Instruction | Simple Instructions |
| more than one cycle per instruction | one cycle per instruction |

E. Differentiate between Simulator and Emulator  

[Marks: 3]

| Simulator | Emulator |
| --- | --- |
| Simulator gives a simulation of a thing that how it will be. It does not communicate with hardware. | Emulator is like a VM which communicates with the hardware. |

<!-- page 3 -->

Consider the following data in RAM (intel architecture). After the execution of the instruction, what will be the value in AX register? Justify your answer.

[Marks 2+2=4]

| 011C |     |     |     |     |
|------|-----|-----|-----|-----|
| ...  | 05  | 00  | 1E  | 00  |
| ...  | BB  | 14  | 02  | FA  |
| ...  | B6  | 00  | 43  | 54  |
| 010D | 05  | 00  | 1E  | 00  |
| 0108 | BB  | 14  | 02  | FA  |
| 0104 | 0A  | 00  | 30  | 45  |
| 0100 | 05  | 00  | 1E  | 00  |

mov ax, [num1]  
Assume num1 is referring to address 0100

AX = 0005

Justification: Due to the concept of little endian second num in RAM is MSB and first num is LSB.

mov ah, [num2+2]  
Assume num2 is referring to address 0104

AX = 45

Justification: Due to the concept of little endian second num is MSB and 1st num is LSB and as we are moving in ah which contain MSB so that's why it will store 45 in it.

G. What is a flag? Give an example of carry and zero flag. Which instruction affects them? Name any two.

[Marks: 2]

Flag are indicators, which store one bit only and are set and reset with respective operations.  
Carry flag: is set when a borrow is taken i.e. when dest<src  
sub ax, bx (ax=1, bx=2) CF=1.  
Zero flag: is set when two num are compared and they are equal.  
cmp ax, 5 (ax=5) ZF=1.

H. Differentiate between a physical address and a logical address?

[Marks: 2]

Physical address is the actual address of the data present in the memory and the logical address is the address of the CS or DS in the memory for starting code.

<!-- page 4 -->

Question No. 2

Consider the formula

$$  
\frac{(x+y+z)^2}{3}  
$$

If you analyze it, you will notice that there are three main operations that are being performed (in order):

i. The sum of x, y and z is being calculated.  
ii. The result of step i is being squared.  
iii. The sum is divided by 3.

Write a 32-bit (nasm) program to create a procedure named sum, square and divide for step i, ii and iii respectively. Write another procedure that will solve the formula given above with the help of the sum, square and divide procedure. The x, y and z values must be passed to the procedure(s) using parameters where necessary. Call this procedure in your main program and print the result on console.



x: dw 1  
y: dw 1  
z: dw 1  
result: dw 0  
len: dw 0  

Global start  
_start:  
    call formula  
    mov eax, 0x4  
    mov ebx, 1  
    mov ecx, result  
    mov edx, len  
    int 0x80  

Sum:  
    push ebp  
    mov ebp, esp  
    push ebx  
    push ecx  
    mov eax, [ebp+8]  
    mov ebx, [ebp+6]  
    mov ecx, [ebp+4]  
    add eax, ebx  
    add eax, ecx  
    pop ecx  
    pop ebx  
    pop ebp  
    ret 6  

Square:  
    push ebp  
    mov ebp, esp  
    mov eax, [ebp+4]  
    mul eax  
    pop ebp  
    ret 2  

Divide:  
    push ebp  
    mov ebp, esp  
    push ebx  
    mov eax, [ebp+4]  
    mov ebx, 3  
    div ebx  
    pop ebx  
    pop ebp  
    ret 2  

Formula:  
    mov eax, x  
    push eax  
    mov eax, y  
    push eax  
    mov eax, z  
    push eax  
    call sum  
    add esp, 12  
    push eax  
    call square  
    add esp, 4  
    push eax  
    call divide  
    add esp, 4  
    mov [result], eax  
    ret

<!-- page 5 -->

d (in order):

call sum  
push eax  
call square  
push eax  
call divide  
mov word[result], eax  
ret.

---

Question No. 3  

[Marks: 10]

Write a 16-bit (nasm) program to create a subroutine “Determinant” which will compute the determinant of a square matrix. Remember, we don’t have 2D arrays in Assembly language to deal with matrix so we are going to consider 1D array as 2D array.

To deal 1D array as 2D array there is a specific logic to calculate the indexes of 2D array so you have to propose that logic/formula and accordingly calculate indexes and calculate the determinant of the matrix. Your subroutine takes matrix as a parameter and return the determinant.

Call the subroutine from the main and display the result on console.

Matrix1: 3,8,4,4  
Output: 4

$$
|A| = \begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc
$$

```text
[org 0x0100]
jmp start

matrix: dw 3,8,4,4

determinant:
    push bp
    mov bp, sp
    push bx
    push cx
    push dx

    mov ax, [bp+4]
    mov bx, [bp+4+6]
    mul bx

    mov cx, [bp+4+2]
    mov dx, [bp+4+4]
    mul dx
    sub ax, cx

    pop dx
    pop cx
    pop bx
    ret 2

Printnum:
    push bp
    mov bp, sp
    push ax
    push bx
    push cx
```

```text
start:
    ; Call determinant subroutine
    push word matrix
    call determinant
    add sp, 2

    ; Display result using Printnum (assuming it's implemented)
    ; (Note: Printnum is not fully implemented in the given code)

    ; Exit program
    mov ah, 4Ch
    int 21h
```

<!-- page 6 -->

push dx  
push es  
push di  
mov ax, [bp+4]  
mov bx, 10  
mov cx, 0  
mov dx, 0  

check:  
    div bx  
    add dl, 0x30  
    push dx  
    inc cx  
    cmp ax, 0  
    jne check  

mov di, 0  
mov ax, 0x8800  
mov es, ax  
mov dh, 0x07  

Printing:  
    pop dx  
    mov [es:di], dx  
    add di, 2  
    dec cx  
    jnz printing  

pop di  
pop es  
pop dx  
pop cx  
pop bx  
pop ax  
pop bp  
ret 2  

start:  
    mov ax, matrix  
    push ax  
    call determinant  
    push ax  
    call print_num  
    mov ax, 0x1  
    int 0x21  
    mov ax, 0x4c00  
    int 0x21

<!-- page 7 -->

No. 4  

[Marks: 5]

Write a 16-bit (nasm) program to create a subroutine that takes one parameter and return 1 if a passed parameter is armstrong number else return 0.

**Armstrong number:**

Armstrong number is a number that is equal to the sum of cubes of its digits.

For example, 0, 1, 153, 370, 371 and 407 are the Armstrong numbers. Let's try to understand why 153 is an Armstrong number.

153 = (1*1*1)+(5*5*5)+(3*3*3)

where:  
(1*1*1)=1  
(5*5*5)=125  
(3*3*3)=27  

So:  
1+125+27=153

```text
org 0x100
jmp start

num: dw 153
result: dw 0

Armstrong:
    push bp
    mov bp, sp
    push bx
    push cx
    push dx

    mov ax, [bp+4]
    mov bx, 10
    mov cx, 0
    mov dx, 0

check:
    div bx
    push dx
    inc cx
    cmp ax, 0
    jne check

L1:
    call cube
    pop dx
    loop L1

    mov ax, [bp+4]
    cmp ax, word [result]
    jnz false
    mov ax, 1
    jmp end

false:
    mov ax, 0
    jmp end

end:
    pop dx
    pop cx
    pop bx
    pop bp
    ret 2

Cube:
    push bp
    mov bp, sp
    push sx
    mov cx, 2
    mov ax, [bp+4]
    ; [handwritten: bp cx ?]
```

<!-- page 8 -->

L2:  
    mul ax  
    loop L2  
    add word[result], ax  
    pop cx  
    pop bp  
    ret

Start:  
    mov ax, num  
    push ax  
    call Armstrong  
    mov ax, 0x4C00  
    int 0x21.
```

<!-- page 9 -->

National University  
of Computer & Emerging Sciences Peshawar Campus

**Program:** Fall-2022  
**Total Marks:** 50 Weightage: 50  
**Course:** Computer Organization & Assembly Language  
**Date:** 30th December, 2022  
**Instructor Name:** Omar Bin Samin  
**Examination:** Final  
**Course Allowed:** 03 hours  

**NOTE:** Attempt all questions

---

**Q1. Print '0' (ASCII: 0x30) on video display memory using string instructions STOS?**  
(CLO: 5) (Marks: 5)

**Q2. If algorithm for P1/SHA is:**  
PUSH AX  
PUSH CX  
PUSH BX  
PUSH BP  
PUSH SP  
PUSH SI  
PUSH DI  
Then, write down the algorithm for POPA?  
(CLO: 4) (Marks: 4)

---

**Q3. a. A machine instruction executes in 6 steps i.e. FI, DI, CO, FO, EI and WO where steps FI and DI take 4 seconds each, CO and FO take 7 seconds each, EI takes 9 seconds and WO takes 8 seconds. There are total of 5 instructions in a process. Calculate total processing time using parallel processing.**  
(CLO: 2) (Marks: 3)

**Q3. b. A machine instruction executes in 6 steps i.e. FI, DI, CO, FO, EI and WO where steps FI and DI take 4 seconds each, CO and FO take 7 seconds each, EI takes 9 seconds and WO takes 8 seconds. There are total of 6 instructions in a process. Calculate total processing time using sequential processing.**  
(CLO: 2) (Marks: 3)

**Q3. c. A machine instruction executes in 6 steps i.e. FI, DI, CO, FO, EI and WO where steps FI and DI take 4 seconds each, CO and FO take 7 seconds each, EI takes 9 seconds and WO takes 8 seconds. There are total of 5 instructions in a process. Calculate total processing time using pipelined processing.**  
(CLO: 2) (Marks: 3)

**Q3. d. A machine instruction executes in 6 steps i.e. FI, DI, CO, FO, EI and WO where steps FI and DI take 4 seconds each, CO and FO take 7 seconds each, EI takes 9 seconds and WO takes 8 seconds. There are total of 12 instructions (60, 11, 12, 14, 15, 16, 17, 18, 19, 20, 110, 111) in a process. Calculate total processing time using pipelined processing where EI is being implemented as 14 and 16 is a jump instruction to 111.**  
(CLO: 2) (Marks: 3)

**Q4. Draw an AX = 0001 and Memory = 0002, swap values of AX and Memory without utilizing stack. BXCX and DX.**  
(CLO: 3) (Marks: 5)

**Q5. Show the values for AX and CF for the given program:**  
mov al, 11001100b  
add al, 1  
mov ax, 0x4c00  
int 0x21  
mov al, 11001100b  
mov al, 1  
mov dx, 0x4c00  
int 0x21  
b [07 03 100]  
mov al, 11001100b  
mov al, 1  
mov dx, 0x4c00  
int 0x21  
% [07 03 100]  
(CLO: 5) (Marks: 2)

<!-- page 10 -->

c. [org 0x100]  
    mov al, 11001100b  
    sal al, 2  
    mov ax, 0x4c00  
    int 0x21  

d. [org 0x100]  
    mov al, 11001100b  
    sar al, 3  
    mov ax, 0x4c00  
    int 0x21  

e. [org 0x100]  
    mov al, 11001100b  
    sal al, 2  
    mov ax, 0x4c00  
    int 0x21  

Q6. Show the values of AX, BX and Stack for all executable instructions.  
(CLO: 5) (Marks: 5)  

[org 0x100]  
mov ax, 2 ;100  
mov bx, 1 ;103  
call function1 ;106  
mov ax, bx ;109  
add ax, 1 ;10B  
sub bx, 1 ;10E  
shl ax, 1 ;112  
pop ax ;114  
mov ax, 0x4C00 ;115  
int 0x21 ;118  
function1:  
    add ax, bx ;11A  
    push 0x112 ;11C  
    ret ;11F  

Q7. Using the given flow chart, solve the following:  
(CLO: 4) (Marks: 5)  


![Flowchart showing START, A=0, Q=0, Count=0, then A=A+30, then decision A<10?, then Q=Q+1 and A=A+31 if Yes, or Count=Count-1 if No, then decision Count=0?, then END if Yes, or loop back if No](assets/fig_p10_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[START] --> B[A ← 0]
    B --> C[Q ← 0]
    C --> D[Count ← 0]
    D --> E[A ← A + 30]
    E --> F{A < 10?}
    F -->|Yes| G[Q ← Q + 1]
    G --> H[A ← A + 31]
    H --> I[Count ← Count - 1]
    F -->|No| I
    I --> J{Count = 0?}
    J -->|Yes| K[END]
    J -->|No| E
```

- The flowchart begins with initialization of A, Q, and Count to 0.
- After A is incremented by 30, a decision checks if A < 10.
- If true, Q is incremented and A is incremented by 31; if false, only Count is decremented.
- The loop continues until Count reaches 0, at which point the process ends.
- The diagram is a loop structure with conditional branching based on A and Count values.

</details>
