# legacy-unsorted

**National University**  
of Computer & Emerging Sciences, Faisalabad Campus  

---

**Program:** BSCS  
**Semester:** Fall 2016  
**Time Allowed:** 1.30 hour  
**Course:** Computer Organization And Assembly Language  
**Examination:** Sessional - I  
**Total Marks:** 20  
**Weightage:** 12  
**Date:** 20-9-2016  
**Instructor:** M. Yousaf  

---

**NOTE:** Attempt all questions.

---

**Q1. (a)** Differentiate between:  
1. Assembler and Linker  
2. Pipelining and Super Scalar Architecture  
3. ASCII Decimal and Decimal  

**(b)** What are the components of an instruction in assembly language?

---

**Q2. (a)** Describe the different stages of instruction execution cycle in detail.  
**(b)** Calculate the following:  
1. Linear Address from the 028F:0030 segment-offset pair  
2. Size of address bus - Maximum memory up to 6GB has to be handled by the CPU  
3. Number of segments, if we divide the 12GB memory into 128KB segments  
4. Two segment-offset pairs that correspond to the linear address 28F30h

---

**Q3. (a)** Describe the storage sizes used in assembly language in detail.  
**(b)** Write a complete program to evaluate the following expression using SAP-1 Architecture and hand assemble it in 16-byte memory:  
$$
10 + 2 * 31 - (4 + 5) * 11
$$

<!-- page 2 -->

**Institution:** National University  
**Department:** Computer & Emerging Sciences, National University Campus  
**Course:** Computer Organization and Assembly Language  
**Semester:** FALL-2013  
**Exam Type:** Midterm  
**Total Marks:** 50  
**Weightage:** 35  
**Date:** 16-09-2013  
**Instructor:** M. Tahaan  

---

**NOTE:** Attempt all questions

---

**(a) Write down the function of the following:**

1. Carry Flag  
2. Instruction Pointer Register  
3. Sign Flag  
4. Overflow Flag  
5. Extended Accumulator Register  
6. Code Segment Register  
7. Zero Flag  

**(b) Differentiate between:**

1. Listing File and MAP File  
2. Fetch and Decode Cycle  
3. Linker and Debugger  

**(c) Calculate the following:**

1. Linear Address: If CS = 4500h and IP = 1234h  
2. Size of address bus: Maximum memory up to 16MB can be attached  
3. Number of segments: If we divide the 64KB memory in to 128KB segments  
4. Number of Pages: If the segment of 64 KB is divided into 4KB Pages  
5. Linear Address size in bits: If 2MB memory is supported  

**(d) Write a program to calculate the sum and difference of 45671234h and 56745h.**

**(e) Write a program to demonstrate the use of Symbolic Constants using Equal Sign, EQU and TEXTequ directives.**

<!-- page 3 -->

Q1 (a) Differentiate between  

1. Assembler and Linker  
2. Pipelining and Super Scalar Architecture  
3. ASCII Decimal and BCD  

(b) What are the components of an instruction in assembly language?

Q2 (a) Describe the different stages of instruction execution cycle in detail.

(b) Calculate the following:  

1. Linear Address from the 028F: 0030 segment-offset pair  
2. Size of address bus: Maximum memory up to 64GB has to be handled by the CPU  
3. Number of segments: If we divide the 12GB memory into 64KB segments  
4. Two segment-offset pairs that correspond to the linear address 28F406

Q3 (a) Describe the storage sizes used in assembly language in detail.

(b) Write a complete program to evaluate the following expression using 8086 Architecture and hand assemble it in 16 byte memory:  
$ 10 - (2 + 3) - (4 + 5) + 11 $

<!-- page 4 -->

**Course:** Computer Organization And Assembly Language  
**Date:** 26-6-2015  
**Instructor:** M. Iqbal  

---

**NOTE:** Attempt all questions.

---

**Q1. (a) Differentiate between**  
1. Assembler and Linker  
2. Pipelining and Super Scalar Architecture  
3. ASCII Decimal and BCD (Binary-Coded Decimal)  

**(b) What are the components of an instruction in assembly language?**

---

**Q2. (a) Describe the different stages of instruction execution cycle in detail.**

**(b) Calculate the following:**  
1. Linear Address from the 028F:0030 segment:offset pair  
2. Size of address bus: Maximum memory up to 6GB has to be addressed  
3. Number of segments: if we divide the 12GB memory into segments of 64KB each  
4. Two segment-offset pairs that correspond to the linear address 0x00000000

<!-- page 5 -->

Q4. (a) Implement the following C++ code in assembly language without using any directives.

```cpp
void selectSort(int arr[], int n)
{
    int pos_min, temp;
    for (int i = 0; i < n - 1; i++)
    {
        pos_min = i;
        for (int j = i + 1; j < n; j++)
        {
            if (arr[j] < arr[pos_min])
                pos_min = j;
        }
        if (pos_min != i)
        {
            temp = arr[i];
            arr[i] = arr[pos_min];
            arr[pos_min] = temp;
        }
    }
}
```

(b) What will be the output of the following code.

```asm
Func1 PROC USES eax esi, pString: PTR BYTE
    mov esi, pString

L1:     mov al, [esi]
            cmp al, 0
            je L3
            cmp al, 01100001b
            jb L2
            cmp al, 01111010b
            ja L2
            and BYTE PTR [esi], 11011111b
L2:     inc esi
            jmp L1
L3:     ret
Func1 ENDP
```

Q5. (a) Write a program to take 10 numbers randomly and out of it calculate the sum of odd numbers without using the DIV instruction and MOD operator.

(b) Write down the effect of each instruction on the flags mentioned against them.

```asm
mov ax, 00FFh          SF=   ZF=   CF=   OF=
add al, 2              SF=   ZF=   CF=   OF=
neg al                 SF=   ZF=   CF=   OF=
sub al, 1              SF=   ZF=   CF=   OF=
add al, 2              SF=   ZF=   CF=   OF=
```

<!-- page 6 -->

Q4. (A) What will be the value in the register against the instructions?  
[5]  
myDouble DWORD 123400h, 00340012h, 56789123h, 78563040h  

```text
XOR eax, eax
MOV eax, WORD PTR myDouble          ; EAX =
MOV al, BYTE PTR [myDouble+6]      ; AL =
MOV ax, WORD PTR [myDouble+7]      ; AL =
MOV eax, DWORD PTR [myDouble+3]    ; EAX =
MOV ax, WORD PTR [myDouble+12]     ; AX =
```

(B) Consider the following function call, write complete code of the AddSub procedure to add argument 1 to 2 and subtract argument 3 from it. Any directives and leave statement should not be used.  
[5]  

```text
PUSH 10h           ; argument 1
PUSH 20h           ; argument 2
PUSH 05h           ; argument 3
CALL AddSub
```

Q5. (A) Write a code to evaluate the following expression using signed 32-bit integers. Do not modify any variables other than RES.  
[4]  

$$
\text{RES} = \frac{X \times 8}{Y - 2} + \frac{Z}{7 \bmod 3}
$$

(B) Considering the given code what will be the status of the stack frame when CalcSum procedure is invoked.  
[6]  

```text
CalcSum PROC USES eax ebx, var1: BYTE, var2: WORD
    LOCAL num1: WORD, num2: DWORD
    mov al, var1
    mov bx, var2
    add ebx, eax
    mov num1, bx
    sub ebx, eax
    mov num2, ebx
    ret
CalcSum ENDP
```

| Stack Frame (Address) | Value |
|-----------------------|-------|
| 1000                  |       |
|                       |       |
|                       |       |
|                       |       |
|                       |       |
|                       |       |
