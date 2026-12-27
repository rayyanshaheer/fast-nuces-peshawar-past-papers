# rescued-fb

National University of Computer and Emerging Sciences  
Peshawar Campus  

CLO 3: Demonstrate the knowledge in applying system software and tools available in modern operating systems.  

---

**Q6.** Consider the code given below for the reader and writer processes from the First Readers-Writers Problem. You are required to identify the errors in the given code, if any. You are required to provide Line No. of the process, Error, Corrected Code and Reason for each error you identify. [Marks: 15]  

```text
// Initialization
Semaphore rw_mutex = 1;
Semaphore mutex = 1;
int read_count = 0;

// Writer
1. while (true)
2. {
3.     wait(rw_mutex);
4. 
5.     /* writing is performed */
6. 
7.     signal(rw_mutex);
8. }

// Reader
1. while (true)
2. {
3.     wait(rw_mutex);
4.     read_count++;
5. 
6.     if (read_count != 0)
7.         wait(mutex);
8. 
9.     signal(mutex);
10. 
11.     /* reading is performed */
12. 
13.     wait(mutex);
14.     read_count--;
15. 
16.     if (read_count == 0)
17.         signal(mutex);
18. 
19.     signal(rw_mutex);
20. }
```

---

**Q7.** Provide C language code for two programs, named `proga` and `progb`. When the user starts `proga`, it creates a child process. The child process loads `progb` in itself, which asks the user to enter an integer. It then prints the factorial of the entered integer. In the meantime, the parent waits for the child to terminate and prints "Goodbye" on the screen before terminating itself. [Marks: 10]  

**A Sample Run for Q7:**  
Child: Enter an integer: 5  
Child: Factorial = 120  
Parent: Goodbye  

---

**Q8.** Name the functions typically called during entry and exit sections of a CSP, which uses mutex locks for synchronization. Also provide pseudocode for these functions. [Marks: 5]

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

b. Determine how many times is height called on node 75? [3]  

c. Diagnose the cause of the slowdown? Identify the problematic part in the code. [3]  

d. Debug the function and write a corrected version that finds the height of a binary tree efficiently. [4]  

Q6: A network router keeps queued packets in a min-heap keyed on priority class (a smaller value is forwarded first). The heap is stored in array heap with the root at index 1, and size holds the number of packets. A junior developer wrote deleteMin() as follows: [15]  

```text
int deleteMin() {
    int minItem = heap[1];
    int last = heap[size]; size--;
    int hole = 1;
    while (2 * hole <= size) {
        int child = 2 * hole;
        if (heap[child] >= last) break;
        heap[hole] = heap[child];
        hole = child;
    }
    heap[hole] = last;
    return minItem;
}
```

Current heap:  

| Index | 1  | 2  | 3  | 4  | 5  | 6  |
|-------|----|----|----|----|----|----|
| Priority | 2  | 5  | 9  | 8  | 6  | 10 |

| Index | 7  | 8  | 9  | 10 | 11 | 12 |
|-------|----|----|----|----|----|----|
| Priority | 15 | 14 | 16 | 13 | 20 | 12 |

a. Trace this code on the heap above and show the array it produces. [6]  

b. Analyze the resulting array to decide whether it is a valid min-heap? If not, name every parent-child pair (indices and keys) that violates the heap order property. [4]  

c. Determine the bugs in the code and state why they occur. [5]  

The End  

Fall 2026 Department of Computer Science

<!-- page 3 -->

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
\text{White} = \max\left(\frac{Red}{255}, \frac{Green}{255}, \frac{Blue}{255}\right)
$$
$$
\text{Cyan} = \frac{\text{White} - \frac{Red}{255}}{\text{White}}
$$
$$
\text{Magenta} = \frac{\text{White} - \frac{Green}{255}}{\text{White}}
$$
$$
\text{Yellow} = \frac{\text{White} - \frac{Blue}{255}}{\text{White}}
$$
$$
\text{Black} = 1 - \text{White}
$$

If the values of $R$, $G$ and $B$ are all zero, then the above calculations are not required. In such a case, simply set $C = M = Y = 0$ and $K = 1$. You are not allowed to use any built-in function to find maximum values.

[Marks: 10]

~~~~ Good Luck ~~~~
