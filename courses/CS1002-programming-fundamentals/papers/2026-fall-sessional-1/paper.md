# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

Source Code for Q3 – With Errors  
```cpp
1.  #include <stdio.h>
2.  int main
3.  {
4.      /*
5.       * Declaring variables
6.       * and initializing them */
7.      int x; y; n = 2;
8.      float average;
9.      x = y = 3;

10.     printf("Enter the updated value of y ");
11.     scanf("%d", y);

12.     if(x = y);
13.         printf("x is equal to y /n");

14.     average = (x + y) / n;

15.     printf("Sum = %d /t Average = %f", x+y, average);
16.     return 0;
17.  }
```

CLO 3: Design and implement algorithms in C/C++ to solve real world problem.

Q4: In computer graphics, colors are specified in Red-Green-Blue (RGB) format for displaying images on monitors. The values of $R$, $G$ and $B$ are expressed as integers from 0 to 255. However, color printers print images in Cyan-Magenta-Yellow-Black (CMYK) format. The values of $C$, $M$, $Y$ and $K$ are expressed as real (floating-point) numbers in the range 0 to 1.

Write a C program that asks the user to input a color in RGB format (three different integer values). The program then calculates the corresponding $C$, $M$, $Y$ and $K$ values for the input color by using the following relationships.

$$
\text{White} = \max\left(\frac{\text{Red}}{255}, \frac{\text{Green}}{255}, \frac{\text{Blue}}{255}\right)
$$
$$
\text{Cyan} = \frac{\text{White} - \frac{\text{Red}}{255}}{\text{White}}
$$
$$
\text{Magenta} = \frac{\text{White} - \frac{\text{Green}}{255}}{\text{White}}
$$
$$
\text{Yellow} = \frac{\text{White} - \frac{\text{Blue}}{255}}{\text{White}}
$$
$$
\text{Black} = 1 - \text{White}
$$

If the values of $R$, $G$ and $B$ are all zero, then the above calculations are not required. In such a case, simply set $C = M = Y = 0$ and $K = 1$. You are not allowed to use any built-in function to find maximum values.

[Marks: 10]

~~~~ Good Luck ~~~~

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

Write a main() that does the following, in this order. It must print nothing except what these steps produce.

1. Create three books with new and store them in an array of three LibraryBook pointers, in this order: ID 101 "Dune", ID 102 "Emma", ID 103 "Ulysses".
2. Call LibraryBook::showStatus().  
3. Call borrowBook() twice on book 101. Call returnBook() once on book 102.  
4. Call LibraryBook::showStatus().  
5. Call borrowBook() on book 103, then returnBook() on book 101.  
6. Call display() on books 101, 102 and 103, in that order, then call LibraryBook::showStatus().
7. Delete book 103, then call LibraryBook::showStatus().  
8. Delete book 101, then book 102, then call LibraryBook::showStatus().

**Expected Output**
```
Total: 3, Available: 3
Already borrowed
Not borrowed
Total: 3, Available: 2
City Library | Book 101: Dune | Available
City Library | Book 102: Emma | Available
City Library | Book 103: Ulysses | Borrowed
Total: 3, Available: 2
Total: 2, Available: 2
Total: 0, Available: 0
```

Fall 2026
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Programming Fundamentals  
**(CS1002)**  

Date: 23rd Sep 2026  
Course Instructor(s): Dr. Hafeez Anwar, Dr. Usman Ali Shah  

**Sessional-I Exam**  
Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 4  


Do not write below this line.  
**Attempt all the questions. Use of CALCULATOR is NOT ALLOWED.**  

---

## CLO 1: Understand basic problem-solving steps and logic constructs.  

### Q1: Give short answers (FIVE or less lines) to the following questions:  
**[Marks: 2.5 × 4 = 10]**  

a. Differentiate between assembly language and machine language.  

b. What is the role of the `main` function in the execution of a C program? Also provide its typical structure.  

c. Compute and then write down the expected output of the following code snippet?  

```c
int x = 5;
printf("a = %d", x / 6 * 3 + 1);
```  

d. Fill in the blanks inside the `printf()` function calls using appropriate format specifier options and escape sequences to match the expected output. You are NOT allowed to use spaces to achieve the required formatting.  

| Source Code | Expected Output |
|-------------|-----------------|
| `float val = 3.149237;`<br>`printf("val = _____ sq-km____", val);`<br>`printf("val = _____ sq-km____", val);`<br>`printf("val = _____ sq-km____", val);` | `val = 3.1492 sq-km`<br>`val =   3.15 sq-km`<br>`val = 3.1     sq-km` |  

---

## CLO 2: Apply basic programming concepts.  

### Q2: Evaluate the following expression to determine the value finally stored in the variable `x`. It is important to show the steps that result in your final answer.  
**[Marks: 5]**  

```c
int x = 10 % 6 / 5 + 4 < 5 || 2 * sizeof(int) > 6 && 2 / 3;
```  

### Q3: Identify all the mistakes (logical and syntax errors) in the following C program. You are required to ONLY provide a table with the following format.  
**[Marks: 5]**  

| Line No. | Type of Error (Syntax or Logical) | A Brief Explanation of Error | Corrected Line of Code |
|----------|-----------------------------------|------------------------------|------------------------|
|          |                                   |                              |                        |  

---

Fall 2026  
Department of Computer Science
