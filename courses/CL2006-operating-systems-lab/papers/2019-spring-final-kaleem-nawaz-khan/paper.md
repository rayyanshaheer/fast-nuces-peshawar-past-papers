# CL2006 — Operating Systems Lab (Spring 2019 Final Exam)

**National University of Computer & Emerging Sciences — Peshawar Campus**  
**Program:** CS  
**Semester:** Spring-2019  
**Examination:** Final Exam  
**Time Allowed:** 120 minutes  
**Total Marks:** 40 (Weightage: 40%)  
**Date:** 14th May 2019  
**Instructor:** Kaleem Nawaz Khan  

---

**1.** Your task is to take data in the form of Matrix from a file i.e. `file.txt`. The rows contain processes and while the columns contain resources. Your code should be generic i.e. should be for any number of process and any number of resources. You need 3 kind of matrixes i.e. Allocation Matrix and Max Matrix and Need Matrix in `file.txt`. The file should also contain a row vector indicating Available resources list. Now a random number generator will generate a process number that will request for resources and again random number generator will generate amount of each resource in request accordingly. Now use the Banker's Algorithm (given in pdf file but be careful you may need some changes according to the given requirements) to detect whether there is any safe sequence or not if there is no safe sequence, again make a request randomly, this process will continue until a safe sequence is detected. Now use semaphores (`wait` and `signal`) to force the processes/threads to execute in that sequence given by the output of the above algorithm. Consider the processes/threads bodies be like

```c
P1 ()
{
    printf ("Hello! Process 1 is executed");
}
```

**For this task consider number of Processes 4 and number of resources 4.**

**2.** Your task is to read a square Matrix from a `file.txt`. Create two threads first thread will read the even index values of first row of the matrix will add them and place sum in another array and the second thread will read odd index values of first row, will sum them and place the sum in another array in front of the result of first one. Once this process is completed both threads will go to 2nd row of the matrix and will continue with the same task. Both threads will continue till the end of matrix. Once this task is done, another thread will add all the values of the resultant array. All this process is shown in the following figure

![Diagram showing Thread 1 reading even-index cells of each row in a 4x4 matrix (Array 1) and writing row sums into column 0 of a 4x2 matrix (Array 2), while Thread 2 reads odd-index cells and writes row sums into column 1 of Array 2.](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
flowchart LR
    T1["Thread 1 (even-index values per row)"] --> A1["Array 1: 4x4 Square Matrix"]
    T1 --> A2C0["Array 2: 4x2 Result Matrix (col 0)"]
    T2["Thread 2 (odd-index values per row)"] --> A1
    T2 --> A2C1["Array 2: 4x2 Result Matrix (col 1)"]
```

- `Array 1`: 4×4 square matrix of input values (rows processed sequentially from row 1 to row 4).
- `Array 2`: 4×2 resultant matrix storing `(even-index sum, odd-index sum)` per row in front of each other.
- `Thread 1` writes to column 0 of `Array 2`; `Thread 2` writes to column 1 of `Array 2`; after all rows complete, another thread sums all values in `Array 2`.
</details>
