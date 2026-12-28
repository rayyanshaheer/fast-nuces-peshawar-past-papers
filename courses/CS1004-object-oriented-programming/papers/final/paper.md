# final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** _________________________  
**Program:** BS (CS)  
**Semester:** Fall 2018  
**Time Allowed:** 3:00 hour  
**Course:** Computer Programming  

**Examination:** Final  
**Total Marks:** 60  
**Date:** Dec 26, 2018  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions and there should be no syntax mistake.

---

## 1  
The history teacher at your school needs help in grading a True False test. The students' IDs and test answers are stored in a file. The first entry in the file contains answers to the test in the form:

```
TFTFTFTTTTFTFTFTFT
```

Every other entry in the file is the student ID, followed by a blank, followed by the student’s responses. For example, the entry

```
ABC54301 TFTFTFTT TFTFTFTFT
```

Indicates that the Student ID is ABC54301 and the answer to question 1 is true, the answer to question 2 is false, and so on. This student did not answer question 9. The exam has 20 questions, and the class has more than 150 students. Each correct answer is awarded two points, each wrong answer gets -1 point, and no answer gets 0 points. Write a program that processes the test data. The output should be student’s ID, followed by the answers, followed by the test score, followed by the test grade. Assume the following grade scale: 90% - 100%, A; 80% - 89.99%, B; 70% - 79.99%, C; 60% - 69.99%, D; and 0% - 59.99%, F.

**15 marks**

---

## 2  
Write a program to calculate student’s average test scores and their grades. You may assume the following input data stored in txt file:

```
Johnson 85 83 77 91 76
Aniston 80 90 95 93 48
Cooper 78 81 11 90 73
Gupta 92 83 30 69 87
Blair 23 45 96 38 59
Clark 60 85 45 39 67
Kennedy 77 31 52 74 83
Bronson 93 94 89 77 97
Sunny 79 85 28 93 82
Smith 85 72 49 75 63
```

Use three dynamic arrays: a one-dimensional array to store the student’s names, a (parallel) two-dimensional array to store the test scores, and a parallel one-dimensional array to store grades. Your program must contain at least the following functions: a function to read and store data into two arrays, a function to calculate the average test score and grade, and a function to output the results. Have your program also output the class average.

**15 marks**

<!-- page 2 -->

3 Write a template class Point with two class parameters representing the two coordinates of the Point. Include public methods to display and set the data values as well as a function that swaps the values so that, after the swap, the first element is cast into the second and the second into the first. Also write a main function that creates a Point object and calls the public methods. 10 Marks

4 Write a class that contains two class data members numBorn and numLiving. The value of numBorn should be equal to the number of objects of the class that have been instanced. The value of numLiving should be equal to the total number of objects in existence currently (i.e., the objects that have been constructed but not yet destructed.) 10 Marks

5 Declare a class named Triple with three private data members (floats) x, y, and z. Provide public functions for setting and getting values of all the private data members. Define a constructor that initializes the values to user-specified values or, by default, sets the values all equal to 0. Also overload the following operators:

i. Addition so that corresponding elements are added together  
ii. Insertion operator so that it displays the Triple in the form "The triple is (x, y, z)."  
iii. Assignment that copies x to z, y to x, and z to y. 10 Marks

(Count +)

<!-- page 3 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** ______BS-CS_________ (e.g. FE12ABC)  
**Semester:** Spring – 2018  
**Time Allowed:** 3:00 hour  
**Course:** ______Computer Programming_________  

**Examination:** FINAL  
**Total Marks:** 50  **Weightage:** 45  
**Date:** 10-05-2018  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1. a. Consider a class A given below, if we derive classes B and C from class A. Consider the class D and main() given below. Comment whether highlighted function call objD.show() will execute without any problem or not. If not then explain what is the problem and how it can be resolved.

```cpp
class A{
    protected: int a;
    public: void show(){
        cout<<a;
    }
};

class D: public B, public C{
    public: void show(){
        cout<<"D class.";
    }
};

void main(void){
    D objD;
    objD.show();  // highlighted function call
}
```

**b. Elaborate for what purpose we can use this module.**

```cpp
void abc(char dest[], char source[], int start, int end)
{
    for(int i = start; i <= end; i++)
        dest[i] = source[i];
}
```

---

## Q2. a. Write a program that takes a string at runtime and displays it in reverse order using recursion.

**b. Make a class “Queue” with QInsert() method for insertion of elements in “Queue”. Make it a general queue and its object should be able to declare a “Queue” for any data type.**

---

## Q3. Make a class Matrix_2D that will be used to store a 2 x 2 matrix and overload the following operators for it.

a. Insertion and Extraction Operator.  

b. Unary Decrement Operator both Postfix and Prefix Form.  

c. Binary Addition and Subtraction Operator.  

d. Relational Greater than and Equality Operator.

---

Computer Programming
