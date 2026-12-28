# 2026

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Operating Systems**  
**(CS 2006)**  

**Final Exam**  
Total Time (Hrs):  
Total Marks:  
Total Questions:  

Date: 12th May 2026  
Course Instructor(s): Dr. Usman Ali Shah  

Roll No  
Section  
Student Signature  

The use of calculators is STRICTLY PROHIBITED.  
Do not write below this line.  
Attempt all the questions.  

---

**CLO 1: Understand the characteristics of different structures of the Operating Systems and identify the core functions of the Operating Systems.**

---

**Q1: Give short answers of seven or less lines to the following questions:**  

[Marks: 5*5=25]

a. What is meant by the term convoy effect? Does any scheduling algorithm suffer from this effect? If yes, explain why?

b. How does increasing and decreasing the quantum affect the performance of Round-Robin scheduling algorithm?

c. Using a well-labelled figure only, show the typical structure (vertices and edges) of a wait-for graph. Also, describe its usage in two or three sentences.

d. What is meant by the term external fragmentation? How do we solve this problem?

e. What are the two main techniques used by an OS to ensure that compaction does not interfere with the I/O operation of a process while shifting it from one place in main memory to another?

---

**Q2: There are different sections in the memory layout of any process.**

Draw a figure showing different sections of the memory layout alongside the given source code and then draw arrows to indicate which part of the code corresponds to which section in the memory layout.  

[Marks: 5]

**Source Code for Q2**

```cpp
#include <stdio.h>
#include <stdlib.h>

int x;
int y = 15;

int main(int argc, char *argv[])
{
    int *values;
    int i;
    values = (int *)malloc(10 * sizeof(int));
    for(i = 0; i < 10; i++)
        values[i] = i;
    return 0;
}
```
