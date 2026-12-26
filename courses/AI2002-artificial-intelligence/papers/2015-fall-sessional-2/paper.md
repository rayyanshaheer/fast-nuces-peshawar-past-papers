# fall

## page_01.jpg (`page_01.jpg`)
_Transcribed by `qwen2.5vl:7b` in 10.8s_

**National University**  
of Computer & Emerging Sciences Peshawar Campus

| **Student Name:** | **Owais** |
| **Program:** | **BS-CS** |
| **Semester:** | **FALL - 2015** |
| **Time Allowed:** | **1:00 hour** |
| **Course:** | **Computer Organization and Assembly Language** |
| **Roll No.:** | **[UNCLEAR]** |
| **Examination:** | **Sessional II** |
| **Total Marks:** | **30** |
| **Weightage:** | **15** |
| **Date:** | **29-10-2015** |
| **Instructor:** | **M. Tehseen** |

**NOTE:** Attempt all questions.

**Q1:** Write a program that generates a random integer and sort out whether it is prime or not by using user defined procedure. **[10 marks]**

**Q2:** Implement the following C++ code without using .if and .while directive. **[6 marks]**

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

b. What will the output of the following code. **[4 marks]**

```cpp
.code
mov esi,OFFSET array
mov ecx,LENGTHOF array
next:
    test WORD PTR [esi],8000h
    pushfd
    add esi, TYPE array
    popfd
    loopnz next
    jnz quit
    sub esi, TYPE array
quit:
```

**Q3:** Write a program that takes a string at runtime and convert all the characters to upper case using indexed operand with index scaling technique. **[7 marks]**

**Q4:** What will be the value in the register against the instructions. **[3 marks]**

```cpp
myDouble DWORD 87654321h
mov al,BYTE PTR myDouble
mov al,BYTE PTR [myDouble+1]
mov al,BYTE PTR [myDouble+2]
mov ax,WORD PTR myDouble
mov ax,WORD PTR [myDouble+2]
mov al,BYTE PTR [myDouble+3]
```
