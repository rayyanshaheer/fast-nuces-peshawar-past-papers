# final

National University of Computer and Emerging Sciences  
Peshawar Campus

main() function, create multiple user objects, call the registration methods, and then call the logout function. [10 marks]

**Input:**
```
User 1
101
Ali
ali@gmail.com
```

**Output:**
```
User Registered Successfully
ID: 101
Username: Ali
Email: ali@gmail.com

Current Registered Users: 1
Ali logged out
```

---

Q3. Write a C++ program to implement a payment system. Create an abstract class PaymentMethod with a pure virtual function processPayment(float amount). Then create three derived classes CreditCardPayment, PayPalPayment and BankTransferPayment. Each class should override the processPayment() function.

1. CreditCardPayment deducts 2% service fee from the amount
2. PayPalPayment deducts 5% service fee from the amount
3. BankTransferPayment deducts 1% service fee from the amount.

In the main function, allow the user to select a payment method and enter an amount. Ensure that the withdrawal amount is greater than zero and the account balance is greater than 500 before processing the payment. Use a base class pointer to implement run time polymorphism and show the final amount after service fee deduction.

**Input:**
```
Enter Choice: 2
Enter Account Balance: 1000
Enter Payment Amount: 800
```

**Output:**
```
Select Payment Method
1. Credit Card Payment
2. PayPal Payment
3. Bank Transfer Payment

PayPal Payment Processed
Service Fee (5%): 40
Final Amount: 760
```

Spring 2026
Department of Computer Science

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS)  
**Semester:** Fall – 2015  
**Time Allowed:** 2:00 hour  
**Course:** Comp. Org and Assembly Language Lab  

**Examination:** Final Lab Exam  
**Total Marks:** 40   **Weightage:** 40  
**Date:** December 05, 2015  
**Instructor:** Ahsina Zohra  

---

## Instructions:
7. You should have stationary like register and ballpoint to analyze the tasks first.  
8. Ensure that your environment is working properly.  
9. No discussion is allowed during tasks solution.  
10. Attempt all questions yourself.  
11. Submission of all tasks’ solutions is necessary in any way.  
12. Tasks completed in specified time will be graded.  

Cheating is strictly prohibited otherwise rules as per university will be applied as a result of F-Grade in lab.

---

## Task-2: Write a program that
- Take string as an input from the user (write procedure)  
- Find the frequency of each character in string (write recursive procedure)  
- Store its frequency in array (write procedure)  
- At the end, display the character and its frequency (write procedure).  

## Task-3: Write a program that (write procedure for each step)
- Create a Struct of employee with attributes: {name, education, experience, salary history (contains last four salary information), expected salary}  
- Create an array of three employees  
- Initialize the values  
- Based on salary history, education and experience calculate the expected salary of each employee and store in expected salary attribute  
  **Note:** expected salary = (sal1/10 + sal2/10 + sal3/10 + sal4/10) * (experience/4) + sal4  
- Display all employees’ data along with calculated expected salary in proper format.  

Best of Luck

<!-- page 3 -->

# National University of Computer and Emerging Sciences
## Peshawar Campus

---

### Question # 04:
Determine the final values of the registers and memory locations after execution.

```text
org 0x0100
mov ax, [num1]
mov bx, [num1+2]
add ax, bx
mov bx, [num1+4]
add ax, bx
mov [num1+6], ax
mov bx, num1
add bx, 6
mov ax, [bx]
add ax, [num2]
mov [num2+2], ax
mov ax, 0x4c00
int 0x21

num1: dw 0x0100, 0x0200, 0x0300, 0
num2: dw 0x0050, 0
```

**Calculate:**

(a) Calculate value of AX before the termination instruction.

(b) Calculate value of BX before the termination instruction.

(c) Show value at NUM1+6 (word at this location. Not byte).

---

### CLO Statements:

**CLO 1:** Demonstrate the basic concepts of computer organization including CPU, memories, and Input/output and explain their purposes and interactions.

**CLO 2:** Describe the working of important x86/88 assembly primitives, including arithmetic, branching, bit manipulation, addressing modes and interrupt handling.

**CLO 3:** Apply the knowledge of Intel x86/88 architecture to develop moderately complex and well-modularized assembly programs.

---

### Important Instructions:
You have to strictly organize your answer sheet as given below. Marks will be deducted if these instructions are not followed. The remaining pages may be used for the rough work.

- Question 1: Pages 2-3 of your answer sheet
- Question 2: Page 4 of your answer sheet
- Question 3: Page 5 of your answer sheet
- Question 4: Page 6 of your answer sheet

---

*[Figure: Scanned document with exam question and instructions]*

<!-- page 4 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** Fall 2018  
**Time Allowed:** 3:00 hour  
**Course:** Computer Organization and Assembly Language  

**Examination:** FINAL  
**Total Marks:** 50  
**Weightage:** 40  
**Date:** 24-12-2018  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1. (A) Write a program that will take 20 numbers in an array at run time and calculate the sum of odd numbers. Use indexed operand with index scaling method to access the elements of array.  
[6]

(B) Considering the following sequence of statements write down the status of zero, carry, sign and overflow flags.  
[4]

```text
MOV ax, 00FFh
ADD al, 1
ADD ah, 1
MOV al, -127
SUB al, 2
NEG al
```

---

## Q2. (A) What will be the output of the following code?  
[4]

```text
.data
    buffer BYTE 32 DUP(0), 0

.code
    MOV ecx, 0
    MOV esi, OFFSET buffer
L1:   SHL eax, 1
    MOV BYTE PTR [esi], '0'
    JNC L2
L2:   MOV BYTE PTR [esi], '1'
    INC esi
    INC ecx
    CMP ecx, 32
    JBE L1
```

(B) Translate the following C++ code in assembly without using any directive.  
[6]

```cpp
void main(void){
    int array[4][5];
    int r, c;
    for(r=0; r<4; r++)
        for(c=0; c<5; c++){
            cout<<"Enter Number: ";
            cin>>array[r][c];
        }
}
```

---

## Q3. (A) Calculate the sum of first ten integers, with the help of recursion. Using stack frame method.  
[5]

(B) Make a structure student to store the age, gender name (up to 10 characters) and address (up to 10 characters) of a student. Write a function that will take input in passed object at run time, object should be passed by reference.  
[5]
