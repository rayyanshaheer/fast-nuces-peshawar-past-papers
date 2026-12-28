# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus

# Programming Fundamentals (CS1002)

**Date:** Monday, 15th December 2025  
**Course instructor(s):**  
Dr. Usman Ali Shah  
Dr. Usman Wajid  

**Final Exam**  
**Total Time (Hrs):** 03  
**Total Marks:** 85  
**Total Questions:** 7  

Roll No          Section          Student Signature  


Attempt all the questions.

---

## CLO 1: Understand basic problem-solving steps and logic constructs.  
[5*5 = 25 Marks]

### Q1: Write the short answers to the following:  
**Note:** Giving answers more than five lines long will result in a deduction of marks.

a. What are the benefits of passing arguments to functions by reference over passing them by value?

b. What is the difference between actual parameters (arguments) and formal parameters?

c. Calculate the starting memory address of the element 1 in the following integer 2D array. Assume that the base address of the array is 100.

```
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 1 0 0 0
```

d. What are the differences among the modes "r", "w" and "a" when a file is opened using fopen()?

e. Calculate the number of rows and columns in an int-type 2D array created using the following code.

```c
int **ar = (int**) malloc(3 * sizeof(int*));
for(int i = 2; i > -1; i--)
    ar[i] = (int*) malloc((2 * i + 3) * sizeof(int));
```

---

### Q2: Consider the following piece of code:  
[5 Marks]

```c
1. #include <stdio.h>
2. double box(double L, double W, double H)
3. {
4. ...
5. ...
6. }
7.
8. int main()
9. {
10.    int num1, num2, num3;
11.    double length, width, height;
12.    double volume;
13.    num1 = 6;
14.    num2 = 7;
15.    num3 = 4;
16.
17.    length = 6.2;
18.    width = 2.3;
19.    height = 3.4;
20.
21.    // Statements (a) to (h)
22.
23.    return 0;
24. }
```

---

Fall 2025          Department of Computer Science          Page 1 of 4

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Programs:** BAI-1A, BAI-1B, BSE-1A  
**Semester:** Fall 2025  
**Time Allowed:** 3 hours  
**Course:** CL1002-Programming Fundamentals - Lab  
**Examination:** Final-Term  
**Total Marks:** 100  
**Weightage:** 50  
**Date:** 9 Dec, 2025  
**Instructor Name:** Muhammad Mehdi  

---

## Instructions:

- Attempt all questions. Only concepts covered in the conducted labs may be used.
- An individual may be assigned a straight zero if the submitted task is copied from another individual or the internet.
- Carefully read and understand each problem before attempting a solution.
- To access all the lab manuals follow the following steps:
  - Press Win + R, type `\\172.16.4.253`, and press Enter.
  - Navigate to the following folder: `Lab Instructor Mehdi\PF\Lab Manuals`
- Create a single C file containing the solutions for all four problems.
  - Ensure that your code for each problem is clearly separated and labeled (e.g., `// P1, // P2, // P3, // P4`).
  - Adding comments to necessary parts of your code is mandatory.
  - Name your file strictly using the following format: `rollnumber.c`  
    Example: `[REDACTED].c`

- For your final submission, following steps must be followed:
  - Press Win + R, type `\\172.16.4.253`, and press Enter.
  - Navigate to the following folder: `Lab Instructor Mehdi\PF\Lab Submissions`
  - Copy your final `.c` file and paste it into this folder.
  - Once submitted, you cannot open, modify or resubmit your file.

---

## P1. Series Expansion  
**Marks (25) [TR = 20 M]**

Write a C program to compute the sum of the following alternating series:

$$
S = X^1 - \frac{X^3}{2!} + \frac{X^5}{4!} - \frac{X^7}{6!} + \frac{X^9}{8!} - \frac{X^{11}}{10!} + \cdots
$$

The program must:
```text
[Continuation of instructions not visible in the image]
```

[END OF PAGE]

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Based on the code given above, specify which of the following statements will result in a compile-time error if pasted at Line 21. Also give reasons for errors.  

a. volume = box(length, width, height);  
b. volume = box(length, 3.8, height);  
c. printf("%f\n", box(num1, num3, num2));  
d. printf("%f\n", box(length, width, 7.0));  
e. volume = box(length, num1, height);  
f. printf("%f\n", box(6.2, , height));  
g. volume = box(length * width, height);  

h. volume = box(num1, num2 + num3);  

CLO 2: Apply basic programming concepts.  

Q3: Write down the outputs of the following C programs: [7.5*2 = 15 Marks]  

| Program a: | Program b: |  
|------------|------------|  

| ```cpp  
#include <stdio.h>  
int main()  
{  
    int arr[5] = {10, 60, 90, 120, 150};  
    int* p1 = arr;  
    int* p3 = (int*)(((char*)p1) + 8);  
    int* p2 = p1 + 3;  
    *(p2 - 2) = 77;  

    printf("*p1: %d\n", *p1);  
    printf("*p2: %d\n", *p2);  
    printf("*p3: %d\n", *p3);  
    printf("*(p3+1): %d\n", *(p3 + 1));  
    printf("*(p2+1): %d\n", *(p2 + 1));  
    return 0;  
}  
``` | ```cpp  
#include <stdio.h>  
#include <string.h>  

int countShift(char *p)  
{  
    int sum = 0;  
    char *q = p;  

    while (*q != '\0')  
    {  
        if (*q >= 'a' && *q <= 'z')  
            sum += (*q - 'a');  
        q++;  
    }  
    return sum;  
}  

int main()  
{  
    char text[25] = "code";  
    int res1 = countShift(text);  

    text[1] = text[1] + 2;  
    int res2 = countShift(text);  
    strcat(text, "ab");  

    int res3 = countShift(text);  
    printf("%d, %d, %d\n", res1, res2, res3);  
    return 0;  
}  
``` |  

Fall 2025  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

[5 marks]  

**Q4:** Complete the following C program so that it processes each element of the given 3×3 matrix named `arr` according to the rules given below:  

a. If the element is even, add its value to the variable `sum`.  

b. If the element is odd and greater than 5, increment the counter named `count`.  

c. If the element is odd and less than or equal to 5, subtract it from the variable `sum`.  

After processing all elements, the program prints the final values of `sum` and `count`.  

**NOTE:** You are required to provide only the piece of code for accomplishing the tasks (a), (b) and (c). Your code goes to the place indicated by the comment “YOUR CODE GOES HERE!”.  

| C PROGRAM | EXPECTED OUTPUT: |
|-----------|------------------|

| ```cpp
1. #include <stdio.h>
2. int main() {
3.     int arr[3][3] = {
4.         {2, 5, 8},
5.         {3, 6, 9},
6.         {4, 7, 1}};
7.     int sum = 0;
8.     int count = 0;
9. 
10.     // YOUR CODE GOES HERE!
11. 
12.     printf("sum: %d\n", sum);
13.     printf("count: %d\n", count);
14.     return 0;
15. }
``` | sum: 11<br>count: 2 |

[5 Marks]  

**Q5:** Provide definition of a function which takes a single argument named `n` of type `int`. The function then recursively calculates and returns the sum of the following series.  

$$
\frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \cdots + \frac{1}{n^2}
$$  

**Note:** You are required to provide only the function definition. There is no need to write a complete program.  

**CLO 3:** Design and implement algorithms in C/C++ to solve real world problem.  

[15 Marks]  

**Q6:** A coffee shop is opened at a mall and sells coffee in three sizes: small (9 ounces), medium (12 ounces) and large (15 ounces). The cost of one small cup is $1.75, one medium cup is $1.90, and one large cup is $2.00.  

Fall 2025  
Department of Computer Science

<!-- page 5 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Write a menu-driven program for the coffee shop. Your program should allow the user to do the following through the menu:  

1. Buy coffee in any size and in any number of cups.  
2. At any time, show the total number of cups of each size sold.  
3. At any time, show the total amount of coffee sold.  
4. At any time, show the total money made.  
5. Exit the program  

In addition to main(), your program should contain at least the following functions:  

- A function to buy / sell coffee  
- A function to show the number of cups of each size sold  
- A function to show the total amount of coffee sold  
- A function to show the total money made.  

Note: Your program must not use any global variables to share values among functions.  

---  

Q7: Develop a C program to calculate students’ average test scores and their grades. The program begins by asking user for the total number of students (n) and the number of tests (t) taken by the students. Based on values n and t, the program creates three different arrays in parallel.  

a. A char-type 2D array having n rows to store students’ names as strings.  

b. An int-type 2D array having required number of rows and columns to store students’ test scores.  

c. A char-type 1D array to store students’ final grades.  

After creating the required arrays, the program asks the user to enter name of each student followed by his/her marks in all the tests. The program then calculates grades for each student based on their overall average test score. The grades are determined as shown in the given chart. The program finally displays the grade of each student against his/her name.  

| Grade Chart | | |  
| --- | --- | --- |  
| Percentage of Average Marks | Grade |  
| < 50% | F |  
| ≥ 50% and < 60% | D |  
| ≥ 60% and < 70% | C |  
| ≥ 70% and < 80% | B |  
| ≥ 80% and < 90% | A |  
| ≥ 90% | A+ |  

Note: The tasks of getting user input (names and test marks), calculating averages and grades, and displaying final grades must be performed in three separate functions. Use of global variables is not allowed in this question.  

---  

Fall 2025  
Department of Computer Science
