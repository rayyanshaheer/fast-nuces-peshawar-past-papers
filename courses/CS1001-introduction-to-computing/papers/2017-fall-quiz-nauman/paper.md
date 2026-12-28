# quiz

Q3. Write the output of the following:

3.1 What will the following code display?
```cpp
enum Letters { Z, Y, X };
if (Z > X)
    cout << "Z is greater than X.\n";
else
    cout << "Z is not greater than X.\n";
```

3.2 Assume a function has the following definitions:
```cpp
int enough(int goal)
{
    int n = 1, sum = 1;
    while (sum < goal)
        sum += ++n;
    return n;
}
```
Write the output of the function if 9, 21 and -7 is passed as an argument.
```cpp
cout << enough(9); // Write output
cout << enough(21) << endl;
cout << enough(-7) << endl;
```

3.3 void sub1(float a[], int n)
{
    int i;
    for (i = 1; i < n; ++i)
        a[i] += a[i-1];
}
Write the output of sub1 when float array[] = {5.8, 2.6, 9.1, 3.4, 7.0} and size=5 passed as arguments.

3.4
```cpp
#include <iostream>
using namespace std;
void test(int = 2, int = 4, int = 6);
int main()
{
    test();
    test(6);
    test(3, 9);
    test(1, 5, 7);
    return 0;
}
void test(int first, int second, int third)
{
    first += 3;
    second += 6;
    third += 9;
    cout << first << " " << second << " " << third << endl;
    // Write output only
}
```

Q4. Writing C++ statement(s)

4.1 Convert the following pseudocode to C++ code. Be sure to define the appropriate variables.

- Store 20 in the speed variable.
- Store 10 in the time variable.
- Multiply speed by time and store the result in the distance variable.
- Display the contents of the distance variable.

4.2 Write an if statement that assigns 100 to x when y is equal to 0.

4.3 Define a two-dimensional array of integers named grades. It should have 30 rows and 10 columns. Write code that sums all the elements in the array and stores the sum in the variable total.

Paper Name: CS101 (Introduction to Computing)

<!-- page 2 -->

**Name:** Mehboob Ali  
**Program:** C.S. (B)  
**Semester:** Fall 2017  
**Time allowed:** 10 mins  
**Course:** CS101 Intro. to Computing (A)  
**Examination:** Quiz 01  
**Total marks:** 3  
**Weight:** 1  
**Date:** Sep, 2017  
**Instructor:** Dr. Nauman  

| Q. No.: | 1 | Sum | Sign |
|---------|---|-----|------|
| Scored: |   |     |      |
| Total:  | 3 |     |      |

---

- Attempt all questions on the question sheet.
- Answer the questions as concisely as possible. Please keep your text within the provided space.
- You may use the back of each page for rough work and brainstorming.
- Think about the question before answering. You have a lot of time to solve the paper but every question would require time to see what the examiner wants. Do not rush.
- In case of objective type questions, pick the most appropriate answer and put a checkmark in the box to its left.
- Have fun and enjoy the paper!

---

1. You want to write a piece of code that calculates the angle made by the adjacent leg of a right-angle triangle with its hypotenuse. What inputs would this code require, what type of output will it produce and what assumptions (if any) will be made?


![Diagram of a right-angle triangle labeled with "hypotenuse", "opposite leg", and "adjacent leg"](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Right Triangle] --> B[hypotenuse]
    A --> C[opposite leg]
    A --> D[adjacent leg]
```

- The diagram shows a right triangle with three labeled sides: the hypotenuse (longest side, opposite the right angle), the opposite leg (vertical side), and the adjacent leg (horizontal side).
- The labels are positioned outside the triangle, pointing to the respective sides.
- The right angle is at the bottom-left vertex, between the adjacent and opposite legs.

</details>


---

CS101 Intro. to Computing (A) (Fall 2017 - Quiz 01)
