# sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** FALL – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Computer Organization and Assembly Language  

**Examination:** Sessional II  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 29-10-2015  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1. a. Write a program that generates a random integer and sort out whether it is prime or not by using user defined procedure.  
[10]

---

## Q2. a. Implement the following C++ code without using .if and .while directive.  
[6]

```cpp
a = 1;
sum = 0;
while(a <= 20)
{
    if(a%2 == 0)
        sum = sum + 2;
    a++;
}
```

b. What will the output of the following code.  
[4]

```asm
.code
    mov esi, OFFSET array
    mov ecx, LENGTHOF array
next:
    test WORD PTR [esi], 8000h
    pushfd
    add esi, TYPE array
    popfd
    loopnz next
    jnz quit
    sub esi, TYPE array
quit:
```

---

## Q3. a. Write a program that takes a string at runtime and convert all the characters to upper case using indexed operand with index scaling technique.  
[7]

b. What will be the value in the register against the instructions.  
[3]

```asm
myDouble DWORD 87654321h
mov al, BYTE PTR myDouble          ; AL =
mov al, BYTE PTR [myDouble+1]     ; AL =
mov al, BYTE PTR [myDouble+2]     ; AL =
mov ax, WORD PTR myDouble         ; AX =
mov ax, WORD PTR [myDouble+2]     ; AX =
mov al, BYTE PTR [myDouble+3]     ; AL =
```

---

Page 1 of

<!-- page 2 -->

Q4. (a) Considering the array given below make memory structure to elaborate how it will stored in memory. Start memory offsets from 0210h:  
temp SDWORD 10h, 20h, 30h, 123456h, 12345678h, 8765h  
[5]  

(b) Write a program to demonstrate the use of Symbolic Constants using Equal Sign, EQU and TEXTEQU directives.  
[5]  

Q5. (a) Write a complete code to make an array of type word containing 5 elements and initialize them to 10h, 20h, 30h, 40h, 50h. Finally change the values to 50h, 30h, 40h, 10h, 20h inside an array. The code should be executed in real address mode.  
[5]  

(b) Write a complete program to calculate the sum of given array.  
Array1 WORD 34h, 5678h, 8756h, 4321h  
[5]
