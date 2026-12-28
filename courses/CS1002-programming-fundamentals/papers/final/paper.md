# final

National University of Computer and Emerging Sciences  
Peshawar Campus

Software Engineering  
(CS3009)  
Date: April 13th 2026  
Course Instructor(s)  
Mr. Owais Or Rehman

Sessional-II  
Total Time (Hrs): 2  
Total Marks: 30  
Total Questions: 2



Attempt all the questions.

CLO 1: Understand and explain basic concept of software engineering.

Q1: Attempt the following:

a. Elaborate the difference between the need and the requirements of a system also enlist the characteristics of a good requirement and enlist the 5 elicitation techniques. [5]

b. Why is it important to get the requirements right? Elaborate it and explain your answer with the help of a diagram. [5]

c. Explain the agile manifesto and also discuss that how XP incorporate the principles of agile method. [5]

CLO 2: Implement and develop analysis and design models for some real-world scenarios.

Q2: Scenario: A local bank is upgrading its ATM software to enhance security and user experience. The system must support the following workflow:

Authentication: The user initiates a session by choosing between an ATM Card (requires a 4-digit PIN) or a Fingerprint Scan.

Authorization: The system communicates with the Bank Server to verify credentials. If a PIN is entered incorrectly three times, the card is retained by the machine, and the session ends.

Transaction Selection: Upon successful login, the user selects an account (Savings/Current) and enters a withdrawal amount.

Business Rule Validation: Before processing, the system must verify two conditions simultaneously:

- The requested amount is within the user's Daily Withdrawal Limit.
- The account has a Sufficient Balance.

Execution: If both conditions are met, the bank debits the account, and the ATM dispenses the cash.

Post-Processing: The user is asked if they require a printed receipt. If "Yes," the receipt is printed.

Session Management: The system asks the user if they wish to perform another transaction.

- If "Yes," the flow returns to the Account Selection screen (the user does not need to re-authenticate).
- If "No," the final balance is displayed, the card is ejected, and the session terminates.

Department of Computer Science

<!-- page 2 -->

# NATIONAL UNIVERSITY
## OF COMPUTER & EMERGING SCIENCES
### PESHAWAR CAMPUS

---

**Name:** Nauman  
**Semester:** Fall 2017  
**Time allowed:** 180 mins  
**Course:** CS101 Intro. to Computing  
**Examination:** Final  
**Total marks:** 40  
**Weight:** 40  
**Date:** December, 2017  
**Instructor:** Dr. Nauman  

---

| Q. No.: | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | Sum | Sign |
|---------|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|----|----|----|----|----|----|----|-----|-----|
| Scored: |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |     |     |
| Total:  | 2 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 2  | 2  | 2  | 3  | 2  | 2  | 1  | 1  | 1  | 1  | 2  | 2  | 3  | 1  |     |     |

---

- Attempt all questions on the question sheet in the provided space. Text outside the given space (or on another page) will not be read.
- Answer the questions as concisely as possible. Please keep your text within the provided space.
- Think about the question before answering. You have a lot of time to solve the paper but every question would require time to see what the examiner wants. Do not rush.
- For all questions, assume you can give a solution in either Python or C/C++ unless specifically mentioned.
- For questions that ask for output of Python code, assume you wrote just the code given in the question in a new Python2.7 notebook cell and no input was given to the interpreter before it.
- Have fun and enjoy the paper!

---

1. What is an API and why is it a useful concept?

   Application Programming Interface — set of functions used to aid abstraction (or delegating tasks to other entities)

   Score  
   / 2

2. In Python, what is the rule for variable scope resolution i.e. is the variable searched for in the local frame or the global frame first? Also mention what happens when it is not found in the first frame where it is searched.

   Local frame first, then global (after that, a NameError)

   Score  
   / 2

---

CS101 Intro. to Computing (Fall 2017 - Final)

<!-- page 3 -->

3. You have the following function for calculating the hyperbolic tangent of an angle starting from a guess g.

```python
def tanh(angle, g):
    t = 0
    # some calculation here
    return t
```

You want to ensure that the code that calls this function does not have to provide a starting guess but still let them pass it if they want. Write a modified function definition that achieves this?

4. What are C/C++ equivalents of Python's local and global frames?

5. What would be the output to the console of the following code:

```python
def foo(x):
    if x < 10:
        return x
    bar(3)
    print x

def bar(y):
    foo(5)
    print y

bar = foo
foo(50)
```

CS101 Intro. to Computing (Fall 2017 - Final) Page 2 of 7

<!-- page 4 -->

6. The following code outputs only one 'y' even though it has two calls to the function del. Explain the reason.

```cpp
#include <iostream>
using namespace std;
int del(int x) {
    cout << 'y' << endl;
    return x != 0;
}
```

```cpp
// continued from the left ...
int main() {
    cout << (del(0) && del(1)) << endl;
    return 0;
}
```

7. Predict the output to the console of the following code snippet:

```python
def c():
    d = {'a': [5, 9, 17], 'b': [7, 87, 'g']}
    for i, v in d.items():
        print v[len(v)-1]
print c()
```

8. Define a function that takes in a number n as its parameter. This function should return a list of tuples as output. The number of elements in this returned list should be equal to n. Each tuple within this list should have 2 elements, which should be exactly 0 and the parameter n.

9. What would the output of the code below?

```python
v = [['a-b-c'], ['x-y-z'], ['to-from-since'], ['4-6', '7-2']]
print [i[0] for i in v if len(i) == 1]
```

CS101 Intro. to Computing (Fall 2017 - Final) Page 3 of 7

<!-- page 5 -->

Score  
/ 2  

10. Sentiment analysis is an important concept used by industries worldwide. The idea is to analyze text written by users and decide whether they feel positively about our product or negatively. For example, if a user says, “This phone is boring”, we would consider this a negative review. On the other hand, if the user says, “This phone is great”, it would be considered a positive review.

A basic technique for this analysis is to count the number of positive and negative words in a review. In the above two examples, the word ‘boring’ has a score of -1 since it is negative while the word ‘great’ has +1 score. Total score of a sentence is calculated by summing over individual word scores.

For this question, assume we already have a function called `get_word_sentiment_score` that takes in a word as a string parameter and returns the score of that word.

You need to write a function, `get_total_sentiment_score`, that takes in a list of words as parameter and calculates the total sentiment score for these words using `get_word_sentiment_score` mentioned above.

```python
def get_total_sentiment_score(words):
    score = 0
    for w in words:
        score += get_word_sentiment_score(w)
    return score
```

Score  
/ 2  

11. (This is a continuation of the previous question.) Write another function, `get_sentence_sentiment_score`, that takes in a sentence in the form of a single string as a parameter and calculates the score of the whole sentence using the function defined above.

```python
def get_sentence_sentiment_score(sen):
    words = sen.split(' ')
    return get_total_sentiment_score(words)
```

Score  
/ 2  

12. Define a function that takes in a directory and a file name as parameters and joins them together to create a relative path. Make sure your function works correctly for both Linux and Windows.

```python
def f(dir, fn):
    import os
    return os.path.join(dir, fn)
```

CS101 Intro. to Computing (Fall 2017 - Final)

<!-- page 6 -->

Score  
/ 2  

13. Study the following code:  
```python
fname = 'NADRA-data.csv'
with open(fname) as f:
    print f.readline().split('\n')
```
In case the file is not found, this code will throw an IOError. Rewrite the code so that in such a case, a friendly error message "File was not found", should be shown instead. However, if another type of error comes up, that should still be raised.

```python
try:
    fname = 'NADRA-data.csv'
    with open(fname) as f:
        print f.readline().split('\n')
except IOError:
    print 'File was not found'
```

Score  
/ 3  

14. Write a function that takes in a string as a parameter and finds out how many vowels (a, e, i, o and u) it has.

```python
def vowel_count(s):
    vowels = ['a', 'e', 'i', 'o', 'u']
    count = 0
    for c in s:
        if c in vowels: count += 1
    return count
```

Score  
/ 2  

15. When is a function prototype needed in C/C++?  
When the function is defined after it is called (in source code sequence)

Score  
/ 2  

16. In C/C++, what does the name of an array evaluate to?  
Starting address

Score  
/ 1  

CS101 Intro. to Computing (Fall 2017 - Final)

<!-- page 7 -->

17. Following is an iteration in Python. What would be its equivalent in C/C++?

```python
for i in range(2, 20): print i
```

```cpp
for (int i = 2; i < 20; i++) {
    cout << i << endl;
}
```

18. Why is passing an argument by reference considered bad design?

Because it breaks abstraction (or any variant of this answer)

19. In continuation of the previous question: what would be an alternative (and better) method of allowing a function to modify the calling function’s variables?

Pass the address explicitly.

20. Write code to define a structure called grocery_item. It should have two pieces of information: item’s name and quantity required.

```cpp
struct grocery_item {
    string name;
    int quantity;
};
```

21. In continuation of above: define another structure grocery_list. This structure should be able to store two things: name of the list and a pointer that can hold an address of a grocery_item variable.

```cpp
struct grocery_list {
    string list_name;
    grocery_item *p;
};
```

CS101 Intro. to Computing (Fall 2017 - Final)

<!-- page 8 -->

22. What would be written to the console as a result of running this program?

```cpp
#include <iostream>
using namespace std;

void test(int *p) {
    p++; p++;
    *p = 10;
}

// continued on the right ...
```

```cpp
int main() {
    int a[] = {1, 7, 5, 4, 2, 1};
    test(a);

    for(int i = 0; i < 6; i++)
        cout << a[i] << " ";

    return 0;
}
```

23. Bonus question: Write names of two logging levels.

— End of Exam —

CS101 Intro. to Computing (Fall 2017 - Final) Page 7 of 7

<!-- page 9 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:** _______________  
**Program:** CS  
**Semester:** Spring – 2015  
**Time Allowed:** 120 minutes  
**Course:** Computer Programming Lab (CL103)  
**Examination:** Lab Exam  
**Total Marks:** 40  
**Weightage:** 40  
**Date:** 29/05/2015  

---

**NOTE:** Attempt all questions.

---

## Question # 1:  
**(Marks 30)**

Create a class named `Matrix`. It should contain the following:

- A pointer to pointer using which the user will create a 2 dimensional dynamic array.
- A constructor which should take two parameters, the constructor should create a two dimensional array having the number of rows and columns passed to the constructor as parameters.
- A destructor which will delete the two dimensional array created by the constructor.
- A function named `insertMatrix()` to fill the matrix, the function should ask the user to enter the data.
- A function named `showMatrix()` to show the matrix in a proper format.
- A function named `transpose()` to calculate the transpose of the matrix (see the figure below for information about transpose).
- An overloaded `+` operator which would add two objects of the class Matrix (Actually adding two matrices).

In `main()`, create four objects of the class `Matrix` and fill the matrices with integer values using the function `insertMatrix()`. Then show the data using the `showMatrix()` function. After that call the `transpose()` function to calculate the transpose of the matrix (for one of the objects) and show the matrix again using the `showMatrix()` function. Add two objects of the class `Matrix` and put the result in the third object. As shown in the example below:

```cpp
Matrix m1, m2, m3, m4;

m1.insertMatrix();
m1.showMatrix();
m1.transpose();
m1.showMatrix();

m2.insertMatrix();
m3.insertMatrix();

m4 = m2 + m3;

m4.showMatrix();
```

**Fig.1. Sample code in main()**

---

### Points Breakdown

- The constructor and destructor (with proper code) will earn you 10 points.
- The `insertMatrix()` and `showMatrix()` functions (with proper code) will earn you 5 points.
- The `transpose()` function and the overloaded `+` operator will earn you 15 points.

---


![Transpose of a Matrix](assets/fig_p09_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| 6  4  24 |^T = | 6  1 |
| 1 -9   8 |     | 4 -9 |
|          |     |24  8 |

| matrix       | it's transpose |
|--------------|----------------|
| a  c  b      | a  b  c        |
| b  a  c      | c  a  b        |
| c  b  a      | b  c  a        |

A = 
| 1  2 |
| 3  4 |
| 5  6 |

A^T = 
| 1  3  5 |
| 2  4  6 |
```

**Notes:**
- The figure displays three examples of matrix transposition.
- The first example shows a 2×3 matrix transposed into a 3×2 matrix.
- The second example uses symbolic entries to illustrate the transpose operation: rows become columns.
- The third example shows a 3×2 matrix A and its transpose A^T, which is 2×3.
- All matrices are presented in standard bracket notation with superscript T for transpose.

</details>


The figure shows:

- A matrix:  
  $$
  \begin{bmatrix}
  6 & 4 & 24 \\
  1 & -9 & 8
  \end{bmatrix}
  \quad
  \text{its transpose} \quad
  =
  \begin{bmatrix}
  6 & 1 \\
  4 & -9 \\
  24 & 8
  \end{bmatrix}
  $$

- A symbolic matrix:  
  $$
  \begin{bmatrix}
  a & c & b \\
  b & a & c \\
  c & b & a
  \end{bmatrix}
  \quad
  \text{its transpose} \quad
  =
  \begin{bmatrix}
  a & b & c \\
  c & a & b \\
  b & c & a
  \end{bmatrix}
  $$

- Another example:  
  $$
  A = \begin{pmatrix}
  1 & 2 \\
  3 & 4 \\
  5 & 6
  \end{pmatrix}
  \quad
  A^T = \begin{pmatrix}
  1 & 3 & 5 \\
  2 & 4 & 6
  \end{pmatrix}
  $$

**Fig.2. Transpose of a Matrix**

<!-- page 10 -->

Question # 2:  
(Marks 10)  
Suppose that you have the following structures:

```cpp
struct timeType
{
    int hr;
    double min;
    int sec;
};

struct tourType
{
    string cityName;
    int distance;
    timeType travelTime;
};
```

a. Declare the variable destination of type tourType.

b. Write C++ statements to store the following data in destination: cityName—Chicago, distance—550 miles, travelTime—9 hours and 30 minutes.

c. Write the definition of a function to output the data stored in a variable of type tourType.

d. Write the definition of a value-returning function that inputs data into a variable of type tourType.

Computer Programming Lab (CL103)

<!-- page 11 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** Spring – 2015  
**Time Allowed:** 3:00 hour  
**Course:** Computer Programming  

**Examination:** FINAL  
**Total Marks:** 50  **Weightage:** 40  
**Date:** 05-06-2015  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

**Q1.**  

a. Make a class `DateTime` to store the date and time at the same time with the capability to show long date, short date, short time and date in English.  
[6]  

b. What will be the output of the following code.  
```cpp
void abc(char dest[], char source[], int start, int end)
{
    for(int i = start; i < end; i++)
        dest[i] = source[i];
}
```
[4]  

---

**Q2.**  

a. Write a program that takes a string at runtime and displays it in reverse order.  
[4]  

b. Elaborate the difference between multiple and multi level inheritance with the help of proper example.  
[6]  

---

**Q3.** Make a class to store the charge and mass of electrons and protons, class should be able to calculate the charge to mass ratio. Overload the following operators for it.  
[10]  

a. Insertion and Extraction Operator.  

b. Unary Decrement Operator both Postfix and Prefix Form.  

c. Binary Addition and Subtraction Operator.  

d. Relational Greater than and Equality Operator.  

---

**Q4.**  

a. Elaborate polymorphism with the help of proper example.  
[5]  

b. What are friend classes why we need them, justify your answer with the help of proper example.  
[5]  

---

**Q5.**  

a. Write a program to make an abstract class, which can store the distance in Kilometer and Meters with the following functions in it.  
[5]  

- To read the distance at run time and to show it.  
- Mutator and Accessor functions to change and return both the data members.  

Write the full code to utilize this class functionality.  

b. Discuss the diamond problem and its solution in brief with the help of an example.  
[5]  

---

Paper Name  
Page 1 of
