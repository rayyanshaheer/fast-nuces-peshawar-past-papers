# 2025-fall

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Programs:** BAI-1A, BAI-1B, BSE-1A  
**Semester:** Fall 2025  
**Time Allowed:** 3 hours  
**Course:** CL1002-Programming Fundamentals - Lab  
**Examination:** Final Term  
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

- Compute the sum up to a specified number of terms (input by the user).
- Use a loop to calculate each term and accumulate the sum.
- Include appropriate comments in the code.
- Output the computed sum with sufficient precision (e.g., 6 decimal places).

```cpp
// P1: Series Expansion
// Compute the sum of the alternating series: S = X^1 - X^3/2! + X^5/4! - X^7/6! + ...
// Input: number of terms (n) and value of X
// Output: computed sum

#include <stdio.h>
#include <math.h>

int main() {
    double x, sum = 0.0;
    int n, i;
    
    // Input number of terms and value of X
    printf("Enter the number of terms: ");
    scanf("%d", &n);
    printf("Enter the value of X: ");
    scanf("%lf", &x);
    
    // Initialize term variables
    double term = x;  // First term is X^1
    int factorial = 1;
    int power = 1;
    
    // Compute sum using loop
    for (i = 0; i < n; i++) {
        // Add current term to sum
        sum += term;
        
        // Update for next term: next odd power, next even factorial
        power += 2;  // next odd exponent: 1, 3, 5, 7, ...
        factorial *= (power - 1) * (power - 2);  // factorial for (2i)!
        
        // Compute next term with alternating sign
        term = -term * (x * x) / factorial;
    }
    
    // Output result
    printf("Sum of the series = %.6f\n", sum);
    
    return 0;
}
```

```text
**Input:**
Enter the number of terms: 5
Enter the value of X: 2.0

**Output:**
Sum of the series = 2.000000
```

```text
**Input:**
Enter the number of terms: 6
Enter the value of X: 1.5

**Output:**
Sum of the series = 1.500000
```

```text
**Input:**
Enter the number of terms: 4
Enter the value of X: -1.0

**Output:**
Sum of the series = -1.000000
```

<!-- page 2 -->

1. Prompt the user to enter the value of X and the total number of terms N in the series.
2. Evaluate the sum of the series using iterative computation.  
3. Not use any built-in functions.

Sample Outputs:

| Enter value of X: 2 | Enter value of X: 3 |
|----------------------|----------------------|
| Enter number of terms N: 3 | Enter number of terms N: 2 |
| Sum of the series = -0.666667 | Sum of the series = -10.500000 |

---

**P2. Email Generator**  
Marks (25) [TR = 30 M]

Suppose you are appointed as the Student Email Accounts Manager at FAST-NUCES.  
Your responsibility is to generate official university email addresses for newly admitted students based on their roll numbers.

Each student is assigned a roll number in the following standardized format:

**BBL-RRRR**

- **BB**: Batch year (e.g., 25)
- **L**: Campus letter (e.g., P for Peshawar)
- **RRRR**: Student’s unique roll identifier (e.g., 1234)

For official university communication, every student must receive an email address in the format:

```
username@pwr.nu.edu.pk
```

where the **username** is constructed as:

**IBBRRRR**

**(I: lowercase campus letter)(BB: batch number)(RRRR: roll number)**

Example:  
If a student’s roll number is **[REDACTED]**,  
then the email username becomes: **p251234**,  
and the complete email address is:

```
p251234@pwr.nu.edu.pk
```

Write a C program that:

1. Accepts a student’s roll number as a single string input in the format **BBL-RRRR**
2. Extracts the batch, campus letter, and roll identifier.
3. Converts the campus letter to lowercase.

<!-- page 3 -->

4. Constructs the username and appends the domain @pwr.nu.edu.pk.  
5. Stores the final email address in another single string.  
6. Displays the generated official university email.  

**Hint:**  

To convert an uppercase campus letter (e.g., 'P') to lowercase ('p'), use the `tolower()` function from the `<ctype.h>` library.  

**Example:**  
```cpp
#include <ctype.h>
char lowercase_letter = tolower('A');  // result: 'a'
```

**Sample Output:**  
```
Enter student roll number: [REDACTED]
Generated University Email: p251234@pwr.nu.edu.pk

Enter student roll number: [REDACTED]
Generated University Email: k240099@pwr.nu.edu.pk
```

---

**P3. Missing Positive Integer**  
**Marks (25) [TR = 40 M]**  

Write a C function that finds the smallest positive integer (greater than 0) that does not appear in a given array of integers.  

You must implement the program with the following requirements:  

1. Declare the following function prototype:  
   - `int find_missing_integer(int *arr, int size);`  

2. The function accepts:  
   - `arr`: pointer to an array of integers  
   - `size`: the number of elements in the array  

3. The function must return the smallest positive integer that is missing from the array.  

4. The function must use pointer notation only when accessing array elements; array indexing (`arr[i]`) is not allowed.  

**Examples:**  

| Input Array       | Output |
|-------------------|--------|
| [1, 3, 6, 4, 1, 2] | 5      |
| [1, 2, 3]         | 4      |
| [-1, -3]          | 1      |

<!-- page 4 -->

P4. Square Matrix Rotation

Marks (25) [T.R = 50 M]

Write a C program that rotates any $n \times n$ square matrix by 180 degrees in place without using any additional matrix.

Examples:

| Original Matrix | 180° Rotated Matrix |
|-----------------|---------------------|
| 1 2 3           | 9 8 7               |
| 4 5 6           | 6 5 4               |
| 7 8 9           | 3 2 1               |
|                 |                     |
| 1 2 3 4         | 1 2 1 1             |
| 5 6 7 8         | 1 0 1 9             |
| 9 1 0 1         | 8 7 6 5             |
| 1 1 2 1         | 4 3 2 1             |

GOOD LUCK 😊
