# quiz

# Computer Organization and Assembly Language  
Quiz No. 1  

---

## Q.No.1: Write down the values of the Carry, Sign, Zero, and Overflow flags after each instruction has executed:

a. `mov ax, 7FF0h`  

b. `add al, 10h`  

c. `add ah, 1`  

d. `add ax, 2`  

e. `sub al, -130`  

f. `neg al`  

|   | CF | SF | ZF | OF |
|---|----|----|----|----|
| a | 0  | 0  | 0  | 0  |
| b | 1  | 0  | 1  | 0  |
| c | 0  | 1  | 0  | 1  |
| d | 0  | 1  | 0  | 0  |
| e | 1  | 1  | 0  | 0  |
| f | 1  | 0  | 0  | 0  |

---

## Q.No.2: What will be the final value of EAX, ECX and EBX in this example?

```text
mov eax,0
mov ecx,10
L1: mov eax,3
    mov ecx,5
L2: add eax,5
    loop L2
    loop L1
```

---

## Q.No.3: Write a code to evaluate the given expression by using proper variables.

$$
\text{EAX} = -10 + (55 - 12) - (67 + 1)
$$
