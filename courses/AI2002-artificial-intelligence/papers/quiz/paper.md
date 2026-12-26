# quiz

## page_01.jpg (`page_01.jpg`)
_Transcribed by `qwen2.5vl:7b` in 8.8s_

# Computer Organization and Assembly Language
**Quiz No. 1**

| **Name:** Zerik Sheban | **RollNo:** [REDACTED] |

**Q.No.1:** Write down the values of the Carry, Sign, Zero, and Overflow flags after each instruction has executed:

a. mov ax, 7FF0h
b. add al, 10h
c. add ah, 1
d. add ax, 2
e. sub al, -130
f. neg al

| CF | SF | ZF | OF |
|----|----|----|----|
| a  | 0  | 0  | 0  |
| b  | 1  | 0  | 0  |
| c  | 0  | 1  | 0  |
| d  | 0  | 1  | 0  |
| e  | 0  | 0  | 0  |
| f  | 1  | 0  | 0  |

**Q.No.2:** What will be the final value of EAX, ECX and EBX in this example?

```cpp
mov eax,0
mov ecx,10
L1: mov eax,3
    mov ecx,5
L2: add eax,5
    loop L2
    loop L1
```

**Q.No.3:** Write a code to evaluate the given expression by using proper variables.

EAX = -10 + (55 - 12) - (67 + 1)

```cpp
a1 Dword -10
a2 Dword 55
a3 Dword 12
a4 Dword 67
a5 Dword 1
```
