# 2016-spring

# National University
of Computer & Emerging Sciences Peshawar Campus

**Program:** BSCS  
**Semester:** SPRING – 2016  
**Time Allowed:** 3:00 hour  
**Course:** CS101 (Introduction to Computing)  

**Examination:** Final  
**Total Marks:** 65, **Weightage:** 40%  
**Date:** May 17, 2016  
**Instructor:** Shakir Ullah Shah  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

## Q1. Write answer in one or two sentences

1.1 What is an Embedded Computer?  
[1]

1.2 What is an IP address?  
[2]

1.3 What advantages does a vector offer over an array?  
[2]

1.4 What capability does the fstream data type provide that the ifstream and ofstream data types do not?  
[1]

1.5 Briefly describe what file.seekp(32L, ios::beg);  
[1]

---

## Q2. The following statements have different syntax errors. Rewrite them in the answer sheet in their correct form. Locate as many as you can.

2.1  
```cpp
using namespace std;
int main ()
{
    double number1, number2, sum;
    cout << "Enter a number: ";
    cin >> number1;
    cout << "Enter another number: ";
    cin >> number2;
    sum = number1 + number2;
    cout << "The sum of the two numbers is " << sum << endl;
    return 0;
}
```
[3]

2.2  
```cpp
int x, *ptr;
x = 100; // Store 100 in x
ptr = &x;
```
[2]

2.3  
```cpp
#include <iostream>
using namespace std;
struct TwoVals
{
    int a;
    int b;
};
int main()
{
    TwoVals v;
    v.a = 5;
    v.b = 10;
    cout << v.a << " " << v.b; // should print 5 10
    return 0;
}
```
[4]

2.4  
```cpp
fstream file(ios::in | ios::out);
file.open("info.txt");
if (!file)
{
    cout << "Could not open file.\n";
}
```
[2]

---

Paper Name: CS101 (Introduction to Computing)
