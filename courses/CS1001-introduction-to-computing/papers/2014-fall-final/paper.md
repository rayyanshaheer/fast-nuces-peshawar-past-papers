# final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS-14  
**Semester:** FALL – 2014  
**Time Allowed:** 3:00 hour  
**Course:** Introduction to Computing [REDACTED]  

**Examination:** Final  
**Total Marks:** 150  
**Weightage:** 50  
**Date:** 19/12/2014  

---

**NOTE:** Attempt all questions. (Total Marks: 170)

---

## Section 1

Please write the correct choice (A, B, C or D) in your answers. (Marks: 20)

1. Which of the following is the proper declaration of a pointer?  

   A. int x;  

   B. int &x;  

   C. ptr x;  

   D. int *x;

2. Which of the following gives the memory address of integer variable a?  

   A. *a;  

   B. a;  

   C. &a;  

   D. address(a);

3. Which of the following is a properly defined struct?  

   A. struct {int a;}  

   B. struct a_struct {int a;}  

   C. struct a_struct int a;  

   D. struct a_struct {int a;};

4. Which is not a proper prototype?  

   A. int funct(char x, char y);  

   B. double funct(char x)  

   C. void funct();  

   D. char x();

5. What is the return type of the function with prototype: "int func(char x, float v, double t);"  

   A. char  

   B. int  

   C. float  

   D. double

6. Which of the following is a valid function call (assuming the function exists)?  

   A. funct;  

   B. funct x, y;  

   C. funct();  

   D. int funct();

7. Which of the following is a complete function?  

   A. int funct();  

   B. int funct(int x) {return x=x+1;}  

   C. void funct(int) {cout<<"Hello"}  

   D. void funct(x) {cout<<"Hello"}

8. Which of the following correctly declares an array?  

   A. int anarray[10];  

   B. int anarray;  

   C. anarray[10];  

   D. array anarray[10];

9. What is the index number of the last element of an array with 29 elements?  

   A. 29  

   B. 28  

   C. 0  

   D. Programmer-defined

10. Which of the following is a two-dimensional array?  

    A. array anarray[20][20];  

    B. int anarray[20][20];  

    C. int array[20, 20];  

    D. char array[20];

---

ITC-2014

<!-- page 2 -->

# Section 2:

Attempt any 13 questions from the following questions. Each question carries 10 marks. For question 1 and 2, please be precise in your answers (no more than 4 lines).  
Marks: 130

---

1) What is Data and Information?

2) What is Computer Software?

3) Convert the following numbers:  

   a. (50)₁₀ = ( )₂  

   b. (1010)₂ = ( )₁₀

---

(From Question 4 to 14, please do begin your code from the main() function, no need to write the header statements.)

4) Write a program which  

   a. Declares an int variable marks,  

   b. Ask the user to input the value of marks,  

   c. Using if-else statement, print pass if the marks are greater than 50, else print fail.

5) Write a program that prints table of 2 using any loop.

6) Write a program using for loop for output (a) and while loop for output (b), as shown in the following output:

| OUTPUT (a) | OUTPUT (b) |
|------------|------------|
| 1          | 10         |
| 2          | 9          |
| 3          | 8          |
| .          | .          |
| .          | .          |
| 9          | 2          |
| 10         | 1          |

7) Write a program which shows the following output:

```
*
**
***
****
*****
```

8) Write program which,  

   a. Declare an int type array of 5 elements and  

   b. Initialized it to {2, 4, 6, 8, 10}.  

   c. Send this array to a function Print_Array(). This function has two arguments, the first is the array name and the second is the array size.  

   d. This function should output to the screen all the elements in the array.

9) Write program which,  

   a. Ask the user to enter any number,  

   b. Output its factorial,  

   c. Use the do-while loop to continue the program or to terminate the program.  
   As given in the following output:  
   Enter any integer value: 3  
   Factorial of 3 is 6  
   Do you want to continue (Y/N)?

10) Write a program which,  

    a. Declare and initialize two 2D arrays A and B, representing two matrices, as given below:

    | A = | 1  2  3 |     | B = | 2  2  3 |
| --- | --- | --- | --- | --- |
    |     | 2  1  2 |     |     | 1  1  1 |

ITC-2014

<!-- page 3 -->

11) Write a program which,  

a. Declares two 2D arrays A and B, representing two matrices. Initialized as  

| A = | 2 | 2 | 2 |
|-----|---|---|---|
|     | 1 | 2 | 2 |
|     | 1 | 1 | 2 |

| B = | 2 | 1 | 1 |
|-----|---|---|---|
|     | 1 | 2 | 1 |
|     | 1 | 1 | 2 |

b. Declare a 2D array C, compute C = A × B (matrix multiplication) using loops, and  

c. Show the values of matrix C to the user.  

C =  

| 8 | 8 | 8 |
|---|---|---|
| 6 | 7 | 7 |
| 5 | 5 | 6 |

12) Write a program which,  

a. Declare two int variables x and y,  

b. Ask the user to input values for x and y,  

c. Define two functions for swapping the values of x and y, pass the arguments to the functions by values and by reference, name the function as follows:  

   - swap_by_value();  
   - swap_by_reference();  

13) Write a program which,  

a. Declares two int variables (name it firstvalue and secondvalue) and a single int pointer variable named mypointer.  

b. Assign the address of the firstvalue to the pointer variable mypointer, and using dereferencing operator, assign 10 to the firstvalue, then  

c. Assign the address of the 2nd variable secondvalue to the same pointer variable mypointer and using the dereferencing operator, assign 20 to the secondvalue.  

d. Show the following output:  
   Firstvalue is: 10  
   Secondvalue is: 20  

14) Create a structure STUDENTS, declare two int variables Roll_No and Grades inside this structure.  

a. Declare a variable Ali of type STUDENTS  

b. Initialize Ali Roll_No to 100  

c. Initialize Ali Grades to 3.5  

d. Output the Roll_No and the Grades of Ali to the screen.  

e. Declare another variable Khan of type STUDENTS  

f. Ask the user to initialize Khan, Roll_No and Grades.  

g. Output the Roll_No and the Grades of Khan to the screen.  

15) Write a program which,  

a. Create and open a file called NAMES.txt,  

b. write the Jones, Smith, William and Naveed to the file NAMES.txt and then  

c. close the file NAMES.txt.  

16) Write a program which,  

a. open the file called NAMES.txt (given in Question 20),  

b. read the information from the file NAMES.txt, show the output of the file NAMES.txt to the screen and then  

c. close the file NAMES.txt.  

ITC-2014
