# fall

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

Paper Name
