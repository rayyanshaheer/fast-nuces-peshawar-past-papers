# 2021-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** COAL  
**Semester:** Fall-2021  
**Time Allowed:** 1 hour  
**Course:** EE2003 Computer Organization & Assembly Language  
**Examination:** Sessional-2  
**Total Marks:** 23  
**Weightage:** 15  
**Date:** November 26th, 2021  
**Instructor:** Ms Safia Fatima  

---

**NOTE:** Attempt all questions.

---

## NO ANSWER SHEET REQUIRED

---

### Question No. 1

1. Replace the following valid instruction with a single instruction that has the same effect.

   - `dec cx`  
     `jnz L3`  
     → [Marks: 01]

   - `sub sp, 2`  
     `mov [ss:sp], ax`  
     → [Marks: 01]

   - `pop ip`  
     → [Marks: 01]

---

### Question No. 2

What will be the final value of EAX, ECX, and EBX?

```text
mov eax, 0
mov ecx, 5
mov ebx, 100
L1:
    mov eax, 1
    mov ecx, 2
L2:
    add eax, 2
    sub ebx, eax
loop L2
loop L1
```

EAX = ________  
EBX = ________  
ECX = ________  

[Marks: 03]

<!-- page 2 -->

Question No. 3  
Write a subroutine/ function that takes a string as a parameter. Your subroutine/ function will reverse the string  

For example, string: db “cat”  
After the execution of the function the string will be “tac”  

```text
[org 0x0100]
jmp start
string: db 'cat'
start
Reverse:
    push bp
    mov bp, sp
    push ax
    push bx
    push di
    push dx
    loop1:
main:
    mov bx, string
    mov cx, 3
    push bx
    call reverse
    mov ax, 0x4c00
    int 0x21
```

<!-- page 3 -->

Question No. 4  

[Marks: 12]

Write a 16-bit program in NASM that contains two functions/sub-routines.

1. A function/sub-routine named “Printnum” that takes a number as a parameter and prints it on screen.

2. A function/sub-routine named “sum_odd” that takes an array and the length of the array as parameters. Your function should find the odd numbers from the passed array and store its sum in a local variable. This function also calls another function/sub-routine you defined earlier that is “Printnum”, and passes the local variable that holds the sum to this function as a parameter that will print the sum of odd numbers on a screen/console.

Assume the data is: 2, 3, 4, 5, 6, 4, 5, 6, 7, 8, 0, 8

Write a 16-bit program in NASM that calls the function sum_odd



Printnum:  
    push bp  
    mov bp, sp  
    push ax  
    push es  
    push di  
    dec cx  
    shl cx, 1  
    mov ax, 0xb800  
    mov es, ax  
    mov di, 0  
loop1:  
    mov ah, 0x7  
    mov al, Byte[bp+4]
    mov [es:di], ax
    add di, 2
    loop loop1
    pop di
    pop es
    pop ax
    ret 2

sum_odd:
    push bp
    mov bp, sp
    push ax
    push bx
    push cx
    push dx
    mov bx, [bp-4]
    mov cx, [bp-6]
    mov ax, bx
    div 2
    ; [Red X mark over this line in image, indicating error]
    ; [Red circle with number 3 next to it, indicating error]

main:
    mov bx, data
    mov cx, 12
    push bx
    call Printnum
    call sum_odd
    mov ax, 0x4c00
    int 0x21
