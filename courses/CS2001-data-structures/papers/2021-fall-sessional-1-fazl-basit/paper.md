# sessional-1

```markdown
# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS 20  
**Semester:** FALL – 2021  
**Time Allowed:** 1 hour  
**Course:** Data Structures  
**Examination:** SESSIONAL - I  
**Total Marks:** 30  
**Date:** 18th October, 2021  
**Instructor:** Mr. Fazl-e-Basit  

---

**NOTE:** NO ANSWER SHEET REQUIRED. Attempt all questions.

---

**Q. 1)** Given two arrays `a[]` and `b[]`, each containing N distinct integers. Write a code to determine  
(i) how many integers are placed at same locations with same value in both arrays  
(ii) how many elements are common in both arrays.  
E.g. answer for following two input arrays is (i) 2 (ii) 4  
[8]

| a[] | 2 | 45 | 5 | 7 | 4 | 53 |
|-----|---|----|---|---|---|----|
| b[] | 52 | 7 | 5 | 6 | 4 | 45 |

---

**NOTE:** Use only pointer notation on processing arrays. ZERO credit for using index based solution.

```text
i) Let the size of arrays be = 6.
   *p = a;
   *q = b;
   count = 0;
   for (i = 0; i < 6; i++)
   {
      if (*p == *q)
      {
         count++;
      }
      p++;
      q++;
   }

ii) common = 0;
   for (i = 0; i < 6; i++)
   {
      for (j = 0; j < 6; j++)
      {
         if (*p == *q)
         {
            common++;
         }
         q++;
      }
      p++;
      q = b;  // Reset q to start of b for next iteration
   }
```

```text

```
```markdown

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text

```

```text
[[FIGURE: 200,300,8

<!-- page 2 -->

Q. 2) Consider that Doubly Link List (DLL) of some nodes exists in memory. There is a ‘current’ pointer which points to some node in DLL. Write a program that tells whether ‘current’ pointer is near to the end of DLL or near to the head of DLL or having same distance from both ends. [7]

<!-- page 3 -->

Q. 3) Compute the sum of following series:

$$
X - \frac{X^3}{2!} + \frac{X^5}{4!} - \frac{X^7}{6!} + \frac{X^9}{8!} - \frac{X^{11}}{10!} + \ldots
$$

Your code should take value of 'X' and number of terms to be added i.e. 'N' at run time. E.g. if user inputs X=3 and N=4, then sum of following should be computed: $ 3 - \frac{3^3}{2!} + \frac{3^5}{4!} - \frac{3^7}{6!} $

**NOTE:** No built-in functions are allowed to be used in solution

[8]


<!-- page 4 -->

Q. 4) Consider that Singly Link List (SLL) of some nodes, filled with integer data exists in memory. Write a program that tells how many values are repeated in SLL. [7]
