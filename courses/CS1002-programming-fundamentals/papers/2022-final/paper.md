# 2022-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** Fall-2022  
**Time Allowed:** 03 hours  
**Course:** Programming Fundamentals  

**Examination:** Final  
**Total Marks:** 90 Weightage: 50  
**Date:** 28th Dec 2022  
**Instructor Name:** Maryam Omar  

---

**NOTE:** Attempt all questions.  
**2 Bonus marks** will be awarded for answering the questions neatly.  
When you are done thinking, only then you should begin writing.

---

## 1. What will be the outcome of the following code?

```cpp
#include <stdio.h>
int main()
{
    int amount = 0;
    for(int i = 1; i <= 4; i++){
        for(int j = 1; j <= i; j++){
            for(int k = 1; k <= j; k++){
                if(k != i && k != j && i != j){
                    amount++;
                    printf("%d%d%d ", i,j,k);
                }
            }
        }
    }
    printf("\n%d ", amount);
}
```

[CLO:1, Marks: 10]

---

## 2. The Royal Falcon Company Ltd. computes the electricity bill based on the following matrix:

[CLO:3, Marks: 10]

| Unit Consumed | Charges |
|---------------|---------|
| 0-100         | Rs. 0.50 per unit |
| 101-200       | Rs. 50 plus Rs. 1 per unit over 100 units |
| 201-300       | Rs. 150 plus Rs. 1.50 per unit over 200 units |
| >300          | Rs. 300 plus Rs. 2 per unit over 300 units |

i. Ask user to enter the Past meter reading and current meter reading.  
ii. Find the units consumed.  
iii. Compute the bill according to given matrix.

---

## 3. Write a C program to find second largest and second smallest number in an array of size 10.

[CLO:3, Marks: 10]

**Sample Output:**

```
Input array elements: -7 2 3 8 6 6 75 38 3 2
Output
Second largest = 38
Second smallest = 2
```

---

## 4. A Palindrome is a string that its reverse form is exactly the same. A case-insensitive Palindrome test ignores the cases, for example, “Aba” is a case-insensitive Palindrome. Write a PseudoCode AND C function to test any given strings if they are case insensitive Palindromes. Your functions

<!-- page 2 -->

5. Write a program that will declare and initialize two 2D arrays A and B given as below and check that whether an Additive property λ(A + B) = λA + λB holds or not. λ is an integer having value = 3.

$$  
A = \begin{bmatrix}  
1 & 0 & 3 & 4 \\  
5 & 7 & 3 & 2 \\  
9 & 2 & 6 & 4  
\end{bmatrix}  
\quad  
B = \begin{bmatrix}  
9 & 2 & 6 & 4 \\  
1 & 0 & 3 & 4 \\  
5 & 7 & 3 & 2  
\end{bmatrix}  
$$

[CLO: 3, Marks: 12]

6. a. What will be the output of following program:

```cpp
#include <stdio.h>
int main()
{
    int num1 = 11, num2 = 12, sum;
    int *ptr1, *ptr2;
    ptr1 = &num1;
    ptr2 = &num2;
    printf("Line 1: %p %p\n", ptr1, ptr2);
    printf("Line 2: %d %d\n", *ptr1, *ptr2);
    printf("Line 3: %d %d\n", num1, num2);
    printf("Line 4: %p %p\n", &num1, &num2);
    *ptr2 = 34;
    num1 = *ptr1 + *ptr2;
    sum = num1 + num2;
    printf("Sum = %d\n", sum);
    return 0;
}
```

| Address         | Variable Name | Value |
|-----------------|---------------|-------|
| 00000000062FE08 | num1          | 11    |
| 00000000062FE04 | num2          | 12    |

[CLO: 1, Marks: 13]

b. Consider the code given in part (a) and explain whether the given statements are valid or not.

i. ptr2=&num2;
ii. ptr1=&num1;
iii. num1=&ptr1;
iv. *num2=12;

[CLO: 1, Marks: 10]

7. Create a C programme to store user-provided data in a text file. Your programme must create new file, open it for writing, and then close it afterward. Add a check if the file hasn't been opened at all.

**Test Data:**
Input a sentence for the file : This is the content of the file test.txt.

**Expected Output:**

```text
The file test.txt created successfully.!!
Data stored in a text.txt.!!
File closed.!!
```


[CLO: 1, Marks: 16]

<!-- page 3 -->

8. How many values of the variable num and value must be used to completely test all branches of the following code fragments?

[CLO:2, Marks:5]

```text
if (num > 0) {
    if (value < 25) {
        value = 10 * num;
        if (num < 12)
            value = value / 10;
    }
    else
        value = 20 * num;
}
else
    value = 30 * num;
```

9. What will the output of the following programmes be? Clearly show your work by creating stacks.

[CLO:1, Marks:10]

```cpp
#include<stdio.h>
long convertBinary(int);
int main()
{
    long biNo;
    int decNo;
    printf("\n\n Recursion : Convert decimal number to binary : \n");
    printf("_______________________________________________________\n");
    decNo = 45;
    biNo = convertBinary(decNo); // call the function convertBinary
    printf(" The Binary value of decimal no. %d is : %ld\n\n", decNo, biNo);
    return 0;
}
long convertBinary(int decNo)
{
    static long biNo, r, fctor = 1;
    if (decNo != 0)
    {
        r = decNo % 2;
        biNo = biNo + r * fctor;
        fctor = fctor * 10;
        convertBinary(decNo / 2); // calling the function convertBinary itself recursively
    }
    return biNo;
}
```

<!-- page 4 -->

National University of Computer & Emerging Sciences  
Peshawar Campus  

**Program:** CS  
**Semester:** Fall-2022  
**Time Allowed:** 02 hours 30 minutes  
**Course:** Programming Fundamentals Lab  
**Date:** 13th December, 2022  
**Examination:** Final  
**Total Marks:** 50 Weightage: 50  
**Instructor:** Fariba Laiq  

---

**NOTE:**  
- Attempt all questions.  
- Don’t rush, carefully understand the problem and then go for solution.  
- Understanding the question is the part of Exam.  
- An individual may be assigned a straight-forward 0 if the submitted assessed task is copied/cheated from another individual/internet/found using internet.  
- Create a folder named as Roll number, name and section and paper type i.e. (21P-8721_Zain_4B_Odd), copy all the files (Q1.c, Q2.c), in that folder and submit the folder.  

---

**Paper Type:** Odd  
**[Marks: 10]**  

1. Program to find if the given numbers are Friendly pair or not. Two numbers are said to be a friendly pair if the sum of divisors of first number divided by the number itself is equal to the sum of divisors of the other number divided by the other number itself.  

   For example, 6 and 28 are Friendly Pair.  
   (Sum of divisors of 6)/6 = (Sum of divisors of 28)/28.  

   **Note:** You must pass the two numbers to a function and print the result within the function.

<!-- page 5 -->

Enter your PIN: 0000  
Incorrect PIN. Please enter again: 1234  
Select an option:  
1). Check Balance  
2). Withdraw Cash  
3). Deposit Cash  
4). Exit  
1  
Your current balance is: 1000  
Select an option:  
1). Check Balance  
2). Withdraw Cash  
3). Deposit Cash  
4). Exit  
3

Enter the amount you want to deposit: 2000  
Cash successfully deposited  
Your current balance is: 3000  
Select an option:  
1). Check Balance  
2). Withdraw Cash
3). Deposit Cash
4). Exit
2
Enter the amount you want to withdraw: 1000
Cash successfully withdrawn
Your current balance is: 2000
Select an option:
1). Check Balance
2). Withdraw Cash
3). Deposit Cash
4). Exit

[ Marks: 15 ]

4. Program to find if the given matrix is lower triangular or not. A square matrix is obtained as input from the user, passed to a function, checked if it is lower triangular or not. A square matrix is said to be a lower triangular matrix if all the entries above the main diagonal are zero.

**Input:**

```text
Enter the dimensions of the square matrix: 3
Enter the value at index: 00: 1
Enter the value at index: 01: 0
Enter the value at index: 02: 0
Enter the value at index: 10: 2
Enter the value at index: 11: 3
Enter the value at index: 12: 0
Enter the value at index: 20: 4
Enter the value at index: 21: 5
Enter the value at index: 22: 6
```


**Output:**

```text
The entered matrix is:
1 0 0
2 3 0
4 5 6
Lower triangular matrix
```


Best of luck 😊👍

<!-- page 6 -->

[Marks: 15]

2. Write a program that takes a 2D array as an input and prints the sum of boundary elements of the array.

Eg:  
Entered matrix is:  
1 2 3  
4 5 6  
7 8 9  

Boundary Matrix  
1 2 3  
4   6  
7 8 9  

Sum of boundary is 40  

Note: You must take the dimensions and the elements of the array from user and your program must work correct for any dimensions of the array.

[Marks: 10]

3. Write a C Program that performs ATM transactions. The types of ATM transaction are  
1) Balance checking.  
2) Cash withdrawal.  
3) Cash deposition.  

- Firstly, initialize the ATM pin with 1234 and amount with 1000 in your code.  
- Take the ATM pin as input.  
- If the input pin is equal to the initialized pin, then do the further operations like Balance checking, Cash withdrawal, Cash deposition etc. Repeat the task until the user presses 4 to exit the program.  
- Validate the inputs where required.

<!-- page 7 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

Program: BS (SE)  
Semester: Fall-2022  
Time Allowed: 03 hours  
Course: Programming Fundamentals (CS1002)  

Examination: Final  
Total Marks: 75 Weightage: 50  
Date: 28th December, 2022  
Instructor Name: Ms. Sara Rehmat  

---

**NOTE:** Attempt all questions.

---

## Question 1:  
[CLO 3][Marks: 10]

Write a C program that reads from a text file named “test.txt” placed in the same folder where the program will be saved. The program must find and write each of the following quantities on console:

a. The number of sentences in the file. Every sentence ends at the full stop.  

b. The number of paragraphs in the file. Every paragraph ends at the newline character.  

c. The number of characters in the file excluding the whitespace characters.  

d. The number of digits in the file.  

e. The number of upper-case alphabets in the file.  

f. The number of lower-case alphabets.

---

## Question 2:  
[CLO 3][Marks: 10]

Write a C program that defines two functions for sorting an array of strings and then prints the result of both functions on the console:

a. `sort_alphabetically()` will sort the given array of strings alphabetically.  

b. `sort_lengthwise()` will sort the given array of strings based on the length of strings.

---

## Question 3:  
[CLO 2][Marks: 3*5=15]

An international standard book number (ISBN) is used to uniquely identify a book. It is made of 10 digits, as shown in Figure.


![ISBN diagram with labels: Publisher, Check digit, Country, Book Number, and example ISBN: 0-07-881809-5](assets/fig_p07_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[0-07-881809-5] -->|Publisher| B[Publisher]
    A -->|Check digit| C[Check digit]
    A -->|Country| D[Country]
    A -->|Book Number| E[Book Number]
```

- The diagram visually breaks down an ISBN (0-07-881809-5) into four labeled components using speech bubbles.
- Each component (Publisher, Check digit, Country, Book Number) is connected by a line to the corresponding segment of the ISBN.
- The layout is non-directional; the connections are purely illustrative, not hierarchical or sequential.

</details>


For an ISBN number to be valid, the weighted sum of the 10 digits must be evenly divisible by 11. The tenth digit may be x which indicates 10. To determine the weighted sum, the value of each position is multiplied by its relative position, starting from the right, and the sum of the products is determined.

<!-- page 8 -->

The calculation of the weighted sum for the ISBN shown above is demonstrated in the table below. Since weighted sum i.e., 220 modulus 11 is 0, the ISBN number is valid.

| Code | Weight | Weighted Value |
|------|--------|----------------|
| 0    | 10     | 0              |
| 0    | 9      | 0              |
| 7    | 8      | 56             |
| 8    | 7      | 56             |
| 8    | 6      | 48             |
| 1    | 5      | 5              |
| 8    | 4      | 32             |
| 0    | 3      | 0              |
| 9    | 2      | 18             |
| 5    | 1      | 5              |
|      | Weighted Sum | 220        |

a. Draw a flowchart of the algorithm that determines whether the given ISBN is valid or not.

b. Define a function in C that tests an ISBN to see if it is valid.

c. Call your function with the above example and 0-08-781809-5 (an invalid ISBN—the third and fourth digits are reversed). Print an appropriate message telling whether the ISBN in each call is valid or not based on the value returned by the function.

**Question 4:**

Write a C program to keep records and perform statistical analysis for a class of students. The class may have up to 40 students. There are five quizzes during the term.

a. Define a function that will print the maximum, minimum and average for each quiz.

b. Define another function that prints the average, the maximum and the minimum marks each student has got in all five quizzes.

**Question 5:**

Define a function `find_GCD_LCM()` that finds the Greatest Common Divisor (GCD) and the Least Common Multiplier (LCM) of any two integers passed to it. Please keep the following points in mind:

a. The GCD and the LCM determined by the function must be accessible by the function calling `find_GCD_LCM()`. However, the use of global variables to store GCD and LCM is not recommended.

b. The calculation of the GCD can be done using Euclid’s method of repetitively dividing one number by the other and using the remainder. When the remainder is zero, the divisor has been found. For example, the GCD of 247 and 39 is 13 as shown in Table:

| num1 | num2 | Remainder |
|------|------|-----------|
| 247  | 39   | 13        |
| 39   | 13   | 0         |

2

<!-- page 9 -->

c. The LCM can then be determined as follows:

$$  
\text{LCM} = \frac{\text{num1} \times \text{num2}}{\text{gcd}}  
$$

---

## Question 6:

Write a C program that whenever executed, writes a different random number in the range of 0 to 100 (inclusive) at the end of an existing text file.

[CLO 1][Marks: 8]

---

## Question 7:

The Caesar Cipher technique is one of the earliest and simplest methods of encryption technique. It’s simply a type of substitution cipher, i.e., each letter of a given text is replaced by a letter with a fixed number of positions down the alphabet.

For example with a shift of 2, A would be replaced by C, B would become D, and so on. The method is apparently named after Julius Caesar, who apparently used it to communicate with his officials.

Define the following two functions:

a. `encode()`: The function encodes any given string with any given shift value using Caesar Cipher method.

b. `decode()`: The function decodes any given string encoded with any given shift value.

In `main()` function, write the following statements:

1. Call `encode()` in `main()`.
2. Next, display the string passed to the `encode()` on console.
3. Then call `decode()` in `main()`.
4. Finally, display the string passed to the `decode()` on console.

c. Will both strings displayed on console be the same? Justify your answer.

[CLO 3][Marks: 3+3+2=8]

---

## Question 8:

Write the output of the following piece of code:

```cpp
#include <stdio.h>

void foo1(int, int);
void foo2(int*, int);

int main()
{
    int num1 = 10, num2 = 20;
    int *p = &num1;
    int *q = &num2;

    foo1(num1, num2);
    printf("Values of num1 and num2 are %d and %d\n", num1, num2);
    foo2(p, num2);
}
```

[CLO 1][Marks: 6]

<!-- page 10 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** AI & SE  
**Semester:** Fall-2022  
**Time Allowed:** 02 hours 40 minutes  
**Course:** Programming Fundamentals Lab  

**Examination:** Final  
**Total Marks:** 50 Weightage: 50  
**Instructor:** Muhammad Usman  
**Date:** 14th December, 2022  

---

## NOTE:
- Attempt all questions.
- Don’t rush, carefully understand the problem and then go for solution.
- Understanding the question is the part of Exam.
- Use comments wherever applicable.
- An individual may be assigned a straight-forward 0 if the submitted task is copied/cheated from another individual/internet/found using internet.
- Create a folder named as Paper Type (ODD/EVEN) followed by your Roll number, name and section i.e (ODD_21P-8721_Zain_4B), copy all the files (Q1.c, Q2.c, ...), in that folder and submit the folder.

---

## Paper Type: ODD

---

## Question #1 Cricket Balls to Overs! [Marks 10]

In cricket, an over consists of six deliveries a bowler bowls from one end. Create a function that takes the number of balls bowled by a bowler and calculates the number of overs and balls bowled by him/her. Return the value as a float in main function, in the format **overs.balls**.

### Examples

```
total_overs(2400) → 400
total_overs(164) → 27.2
# 27 overs and 2 balls were bowled by the bowler
total_overs(945) → 157.3
```

<!-- page 11 -->

# 157 overs and 3 balls were bowled by the bowler

```text
total_overs(5) → 0.5
```

**Note:**

The number following the decimal point represents the balls remaining after the last over. Therefore, it will only ever have a value of 1-5.

---

## Question #2

[**Marks 10**]

Create a function that takes an array of integers that represent the amount in dollars that a single stock is worth, and return the maximum profit that could have been made by buying stock on day x and selling stock on day y where y > x.

If given the following array:

```text
[24, 20, 24, 32, 35, 30, 40, 38, 15]
```

your program should return 16 because at index 2 the stock was worth $24 and at the index 6 the stock was then worth $40, so if you bought the stock at 24 and sold it at 40, you would have made a profit of $16, which is the maximum profit that could have been made with this list of stock prices.

If there is no profit that could have been made with the stock prices, then your program should return -1 (e.g. [10, 9, 8, 2] should return -1).

---

## Question #3

[**Marks 10**]

When you borrow money to BUY A HOUSE or a car, or for some other purpose, you repay the loan by making periodic payments over a certain time. Of course the lending company will charge interest on the loan. Every periodic payment consists of the interest on the loan and the payment toward the principal amount. To be specific, suppose that you borrow $1000 at the interest rate of 7.2% per year and the payments are monthly. Suppose that your monthly payment is $25. The interest rate per month is 7.2/12 = 0.6%. The first month’s interest on $1000 is 1000 * 0.006 = 6. Because the payment is $25 and the interest for the first month is $6, the payment toward the principle is 25 - 6 = 19. This means that after making the first payment, the loan amount is 1000 - 19 = 981. For the second payment, the interest is calculated on $981. So the interest for the second month is 981 * 0.006 = 5.886, that is, approximately $5.89. This implies that the payment towards the principle is 25 - 5.89 = 19.11, and the remaining balance after the second payment is 981 - 19.11 = 961.89. This process is repeated until the loan is paid.

<!-- page 12 -->

Write a program that accepts as input, the loan amount, the interest rate per year, and the monthly payment. (Enter the interest rate as a percentage. For example, if the interest rate is 7.2 % per year, then enter 7.2). The program then outputs the number of months it would take to repay the loan.

(Note that if the monthly payment is less than the first month’s interest, then after each payment, the loan amount will increase. In this case, the program must warn the borrower that the monthly payment is too low and with this monthly payment the loan amount could not be repaid.)

---

**Question # 4**  
[Marks 20]

Write a program that can be used to assign seats for a commercial airplane. The airplane has 13 rows, with six seats in each row. Rows 1 and 2 are first class, rows 3 through 7 are business class, and rows 8 through 13 are economy class.

Your program must prompt the user to enter the following information:

1. Ticket type (first class (F), business class (B), or economy class (E))  
2. Row number (1-13)  
3. Desired seat (A-F)


![Seat assignment grid for airplane with 13 rows and 6 seats (A-F) per row, showing available (*) and occupied (X) seats](assets/fig_p12_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| Row   | A   | B   | C   | D   | E   | F   |
|-------|-----|-----|-----|-----|-----|-----|
| Row 1 | *   | *   | X   | *   | X   | X   |
| Row 2 | *   | X   | *   | X   | *   | X   |
| Row 3 | *   | *   | X   | X   | *   | X   |
| Row 4 | X   | *   | X   | *   | X   | X   |
| Row 5 | *   | X   | *   | X   | *   | *   |
| Row 6 | *   | X   | *   | *   | *   | X   |
| Row 7 | X   | *   | *   | *   | X   | X   |
| Row 8 | *   | X   | *   | X   | X   | *   |
| Row 9 | X   | *   | X   | X   | *   | X   |
| Row 10| *   | X   | *   | X   | X   | X   |
| Row 11| *   | *   | X   | *   | X   | *   |
| Row 12| *   | *   | X   | X   | *   | X   |
| Row 13| *   | *   | *   | *   | X   | *   |

</details>


|       | A  | B  | C  | D  | E  | F  |
|-------|----|----|----|----|----|----|
| Row 1 | *  | *  | X  | *  | X  | X  |
| Row 2 | *  | X  | *  | X  | *  | X  |
| Row 3 | *  | *  | X  | X  | *  | X  |
| Row 4 | X  | *  | X  | *  | X  | X  |
| Row 5 | *  | X  | *  | X  | *  | *  |
| Row 6 | *  | X  | *  | *  | *  | X  |
| Row 7 | X  | *  | *  | *  | X  | X  |
| Row 8 | *  | X  | *  | X  | X  | *  |
| Row 9 | X  | *  | X  | X  | *  | X  |
| Row 10| *  | X  | *  | X  | X  | X  |
| Row 11| *  | *  | X  | *  | X  | *  |
| Row 12| *  | *  | X  | X  | *  | X  |
| Row 13| *  | *  | *  | *  | X  | *  |

3

<!-- page 13 -->

Here, * indicates that the seat is available; X indicates that the seat is occupied. Make this a menu-driven program, show the user's choices and allow the user to make the appropriate choices.

Good Luck

<!-- page 14 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** AI & SE  
**Semester:** Fall-2022  
**Time Allowed:** 02 hours 40 minutes  
**Course:** Programming Fundamentals Lab  
**Examination:** Final  
**Total Marks:** 50  
**Weightage:** 50  
**Instructor:** Muhammad Usman  
**Date:** 14th December, 2022  

---

## NOTE:
- Attempt all questions
- Don’t rush, carefully understand the problem and then go for solution
- Understanding the question is the part of Exam
- Use comments wherever applicable
- An individual may be assigned a straight-forward 0 if the submitted task is copied/cheated from another individual/internet/found using internet
- Create a folder named as Paper Type (ODD/EVEN) followed by your Roll number, name and section i.e (EVEN_21P-8721_Zain_4B), copy all the files (Q1.c Q2.c…), in that folder and submit the folder

---

## Paper Type: EVEN

---

### Question #1  
[Marks 10]

Create a function that takes an array of integers that represent the amount in dollars that a single stock is worth, and return the maximum profit that could have been made by buying stock on day x and selling stock on day y where y > x.

If given the following array:  
`[44, 30, 24, 32, 35, 30, 40, 38, 15]`

your program should return 16 because at index 2 the stock was worth $24 and at the index 6 the stock was then worth $40, so if you bought the stock at 24 and sold it on 40, you would have made a profit of $16, which is the maximum profit that could have been made with this list of stock prices.

If there is no profit that could have been made with the stock prices, then your program should return -1 (e.g. `[10, 9, 8, 2]` should return -1).

<!-- page 15 -->

# Question #2 Multiply the number  
[ Marks 10 ]

Jack really likes his number five: the trick here is that you have to multiply each number by 5 raised to the number of digits of each number, so, for example:

```
multiply(3) = 15          // 3 * 5^1
multiply(10) = 250        // 10 * 5^2
multiply(200) = 25000     // 200 * 5^3
multiply(0) = 0           // 0 * 5^1
multiply(-3) = -15        // -3 * 5^1
```

Create a function named `multiply` which would take the number as argument as shown above and return number multiplied by 5 raised to the number of digits in number.

---

# Question #3  
[ Marks 20 ]

Write a program that can be used to assign seats for a commercial airplane. The airplane has 15 rows, with six seats in each row. Rows 1 and 2 are first class, rows 3 through 7 are business class, and rows 8 through 13 are economy class.

Your program must prompt the user to enter the following information:

1. Ticket type (first class (F), business class (B), or economy class (E))
2. Row number (1-13)
3. Desired seat (A-F)

<!-- page 16 -->

| A | B | C | D | E | F |
|---|---|---|---|---|---|
| Row 1 | * | * | X | * | X | X |
| Row 2 | * | X | * | X | * | X |
| Row 3 | * | * | X | X | * | X |
| Row 4 | X | * | X | * | X | X |
| Row 5 | * | X | * | X | * | * |
| Row 6 | * | X | * | * | * | X |
| Row 7 | X | * | * | * | X | X |
| Row 8 | * | X | * | X | X | * |
| Row 9 | X | * | X | X | * | X |
| Row 10 | * | X | * | X | X | X |
| Row 11 | * | * | X | * | X | * |
| Row 12 | * | * | X | X | * | X |
| Row 13 | * | * | * | * | X | * |

Here, * indicates that the seat is available, X indicates that the seat is occupied. Make this a menu-driven program; show the user’s choices and allow the user to make the appropriate choices.

---

**Question # 4** [Marks 10]

When you borrow money to BUY A HOUSE or a car, or for some other purpose, you repay the loan by making periodic payments over a certain time. Of course the lending company will charge interest on the loan. Every periodic payment consists of the interest on the loan and the payment toward the principal amount. To be specific, suppose that you borrow \$1000 at the interest rate of 7.2% per year and the payments are monthly. Suppose that your monthly payment is \$25. The interest rate per month is $7.2/12 = 0.6\%$. The first month’s interest on \$1000 is $1000 * 0.006 = 6$. Because the payment is \$25 and the interest for the first month is \$6, the payment toward the principal amount is $25 - 6 = 19$. This means that after making the first payment, the loan amount is $1000 - 19 = 981$. For the second payment, the interest is calculated on \$981. So the interest for the second month is $981 * 0.006 = 5.886$, that is, approximately \$5.89. This implies that the payment towards the principle is $25 - 5.89 = 19.11$.

<!-- page 17 -->

19.11, and the remaining balance after the second payment is $981 - 19.11 = 961.89$. This process is repeated until the loan is paid.

Write a program that accepts as input, the loan amount, the interest rate per year, and the monthly payment. (Enter the interest rate as a percentage. For example, if the interest rate is 7.2 % per year, then enter 7.2). The program then outputs the number of months it would take to repay the loan.

(Note that if the monthly payment is less than the first month’s interest, then after each payment, the loan amount will increase. In this case, the program must warn the borrower that the monthly payment is too low and with this monthly payment the loan amount could not be repaid.)

---

Good Luck
