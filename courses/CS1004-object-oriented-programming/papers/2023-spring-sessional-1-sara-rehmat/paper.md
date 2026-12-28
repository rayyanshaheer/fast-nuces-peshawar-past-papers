# 2023-spring

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (AI, SE)  
**Semester:** Spring-2023  
**Time Allowed:** 01 hour  
**Course:** Object Oriented Programming (CS1004)  
**Examination:** Sessional-1  
**Total Marks:** 45 Weightage: 15  
**Date:** 13th March, 2023  
**Instructor Name:** Sara Rehmat  

---

**NOTE:** Attempt all questions.

---

## Question 1:  
**Marks: 10, Estimated Time: 15 minutes, CLO: 3**

a. Define an enumerated type `etype` with values that indicate an employee type within an organization. An employee can be a laborer, secretary, manager, accountant, executive or researcher. [1]  

b. Create a structure of type `dateType` that contains three members: the month, the day of the month, and the year, all of type int. [2]  

c. Create a structure called `employeeType` that contains four members: an employee number (type int), the employee’s compensation (in dollars; type float), a variable of type enum `etype` indicating the employee type, and another variable of type struct `dateType` indicating the date of joining. [3]  

d. Initialize a structure variable `newEmployee` of type `employeeType` in a program with the following values: 2914 for employee number, 20 dollars for compensation, secretary as the type of the employee and 14th March, 2023 as the joining date. [2]  

e. Change the day of joining of `newEmployee` from 14th March, 2023 to 11th February, 2023. [2]  

---

## Question 2:  
**Marks: 7, Estimated Time: 5 minutes, CLO: 1**

Give short answers to the following questions:

a. In which situations do we need to explicitly define the destructor and a copy constructor in a class? [3]  

b. Name four principles of Object Oriented Programming. Explain two of them using not more than two lines for each. [4]  

---

## Question 3:  
**Marks: 10, Estimated Time: 15 minutes, CLO: 2**

The following code contains syntactical errors. Rewrite the entire program correctly and highlight the corrections.

```cpp
#include <iostream>
using namespace std

class rectangleType
{
    int length;
    int width;
    static int count;

public:
    void rectangleType(int length, int width)
    {
```

<!-- page 2 -->

count++;  
setDimensions(length, width);  
}

void setDimensions(int l, int w) const  
{  
    if(l > 0)  
        length = l;  
    else  
        length = 0;  
    if(w > 0)  
        width = w;  
    else  
        width = 0;  
}

void printDimensions() const  
{  
    cout << "The length of the rectangle is " << l << " and the width is " << w << endl;
}

rectangleType::count = 0;

int main()  
{
    rectangleType r1, r2(3, -4);
    printDimensions();
    return 0;
}

Question 4:                                                                 Marks: 10, Estimated Time: 15 minutes, CLO: 4
As discussed in the class, it is not a good programming practice to include the specification and implementation details of a class in the user’s program.

a. Using the principle of separation of concerns, divide the corrected code of Question 3 into three files: a header file named “rectangleType.h” containing only class specification, a file “rectangleType.cpp” containing the methods’ definition and a user file called “rectangleTest.cpp” containing the main function. [7]

b. Write statements to compile the rectangleType.cpp and rectangleTest.cpp using command prompt. [3]

Question 5:                                                                 Marks: 8, Estimated Time: 5 minutes, CLO: 2
Add code to the main function of Question 3 that:

a. Allocates dynamic memory for an object of class rectangleType named rectangle. [2]

b. Sets the data members of the object rectangle by calling the setDimensions() method. [2]

c. Write statements to avoid memory leak and dangling pointers in the code. [2]

d. What will be the final value of data member count? Justify your answer? [2]
