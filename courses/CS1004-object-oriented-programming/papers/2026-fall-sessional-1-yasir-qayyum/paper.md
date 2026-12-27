# 2026-fall-sessional-1

National University of Computer and Emerging Sciences  
Peshawar Campus  

**OOP (CL1004)**  
**Mid Term Fall-2026**  
Date: 23-10-2026  
Course Instructor(s)  
Mr. Yasir Qayyum  
Total Time: 90 Mints  
Total Marks: 40  
Total Questions: 3  

Roll No          Section          Student Signature  

Attempt all the questions.  

---

**Q1: Write a function that merges two sorted arrays into one sorted array.** [10]  
You are given two arrays of float values. Both arrays are already sorted from the smallest value to the largest. The two arrays can have different sizes. Inside one array, no value is repeated.  

Use exactly the below function:  
```cpp
int Sorted_Array (const double a[], int sizeA, const double b[], int sizeB, double result[]);
```

The function must:  

- copy the values of both arrays into result so that result is also sorted from the smallest value to the largest, with a value that appears in both arrays stored only once,  
- return the number of values stored in result.  

**Rules:**  
- Use POINTERS to move through the arrays. Do not use [] in the body of the function.  
- Do not change the arrays a and b.  
- You may assume that result is big enough to hold all the values.  

**Example:** the first array is -10.5, -1.8, 3.5, 6.3, 7.2 and the second array is -1.8, 3.1, 6.3. The values -1.8 and 6.3 are in both arrays, so each is stored once. The result is -10.5, -1.8, 3.1, 3.5, 6.3, 7.2, and the function returns 6.  

Write a main() that tests your function on these three pairs of arrays, in this order. Use one result array of 20 elements for all three cases.  

**Case 1:** first array {1.5, 4.5}, second array {0.5, 2.5, 4.5, 9.5}  
**Case 2:** first array {-10.5, -1.8, 3.5, 6.3, 7.2}, second array {-1.8, 3.1, 6.3}  
**Case 3:** first array {1.1, 2.2, 3.3}, second array {2.2, 4.4, 5.5}  

---

Fall 2026  
Department of Computer Science
