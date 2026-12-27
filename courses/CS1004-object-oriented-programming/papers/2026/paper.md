# 2026

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

| Part C: | Part D: |
|---------|---------|

| ```cpp
class Number {
public:
    static int n;

    Number() {
        cout << n++ << endl;
    }

    Number(int i) {
        n = --i;
        cout << n << endl;
    }

    static void somefunc() {
        n = 7;
    }

    Number(Number const &otherNum) {
        cout << otherNum.n++ << endl;
    }

    ~Number() {
        cout << ++n << " ";
    }

    void fun(Number n) {
        cout << n.n << endl;
        n.somefunc();
    }
};
int Number::n = 6;

int main() {
    Number a, b(5), c(b);
    fun(a);
    return 0;
}
``` | ```cpp
class A {
public:
    A() {
        cout << "A's constructor" << endl;
    }

    A(int imaginary) {
        cout << "A's parameter" << endl;
    }

    ~A() {
        cout << "A's destructor" << endl;
    }
};

class B : public A {
public:
    B() {
        cout << "B's constructor" << endl;
    }

    B(int imaginary) {
        cout << "B's parameter" << endl;
    }

    B(A &b) {
        cout << "B's copy constructor" << endl;
    }

    ~B() {
        cout << "B's destructor" << endl;
    }
};

class C : public A {
public:
    C() {
        cout << "C's constructor" << endl;
    }

    C(int imaginary) {
        cout << "C's parameter" << endl;
    }

    C(B &a) {
        cout << "C's copy constructor" << endl;
    }

    ~C() {
        cout << "C's destructor" << endl;
    }
};

int main() {
    B* obj = new B(4);
    delete obj;
    A ob[2](4);
    return 0;
}
``` |

---

**CLO 3:** Apply the basic concepts of Object Oriented Programming (class, object, attributes, data hiding, constructors, destructor, static, constant, object as argument, array of objects) to write C++ programs by using single/multiple objects.

---

| Question 3 | 15 Marks | Estimated time 25 Min |
|------------|----------|------------------------|

Design a Laptop class to manage inventory for an electronics store while strictly enforcing encapsulation. The class must contain these private data members: a variable to track total number of laptops in inventory, the laptop's price (double), manufacturer name (string), model year which once fixed cannot be changed, and serial number (string). There must be a suitable constructor that initializes all data members when a new Laptop object is created.

The class must provide a member function (e.g., `findbestlaptop`) to compare two laptops and determine which one is better based on the following criteria: the laptop with the newer model year is better; if both have the same model year, the one with the lower price is better. The class must include a `show()` function that prints all details of a laptop. [10 marks]

To demonstrate this system:  

(i) In `main()`, dynamically create a one-dimensional array of 5 Laptop objects. You may choose any appropriate sample data for manufacturer name, model year, price, and serial number for each of the 5 laptops. [1 mark]  

(ii) Using the `findbestlaptop` member function you have implemented in the class, determine which laptop meets the customer's preferences (newest model year, with lowest price breaking ties). The laptop object returned from the said functionality should invoke the class's `show()` method to show its complete specification. [2 marks]

---

Spring 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Object Oriented Programming (CS1004)  

**Date:** October 29 2026  
**Course Instructor(s):** M. Zulqarnain  
**Sessional 2 - Exam**  
**Total Time (Hrs.):** 1  
**Total Marks:** 50  
**Total Questions:** 3  

---


**Attempt all the questions.**  

**CLO : 2. Apply OOP concepts to computing problems for the related program.**  

| Question 1 | 5*4 = 20 Marks | Estimated time 20 Min |  
|------------|----------------|------------------------|  
| Write the output for Part A Part C Part D. | | |  

---

### Part A  

```cpp
class Home {
    Home *p;
    int NoOfRoom;
public:
    Home() {
        NoOfRoom = 6;
        p = nullptr;
    }
    Home(int NoOfRoom) : NoOfRoom(4) {
        cout << NoOfRoom << endl;
        p = nullptr;
    }
    Home(Home *x, const int NoOfRoom) : p(x) {
        this->NoOfRoom = NoOfRoom;
        cout << NoOfRoom << endl;
    }
    Home& XYZ() {
        return *p;
    }
    void display() {
        cout << "NoOfRoom = " << NoOfRoom << endl;
    }
};
```

### Part B  

**Identify error in the code**  

```cpp
#include <iostream>
using namespace std;

class integer {
    int i;
    static int count;
public:
    integer(int ii) { i = ii; count++; }
    static void show() {
        cout << "i = " << i << endl;
    }
    static void setI(int ii) {
        this->i = ii;
    }
    static void showCount() {
        cout << "count = " << count << endl;
    }
};
```

---

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Object Oriented  
Programming (CS1004)  
Date: May 12th, 2026  
Course Instructor(s)  
Dr. Bilal khan, M. Zulqarnain  

Final Exam (Spring 2026)  
Total Time (Hrs.): 3  
Total Marks: 100  
Total Questions: 6  

Roll No  
Section  
Student Signature  


Attempt all the questions.  

CLO 2: Write C++ programs that employ the use of pointers and structures (records).  

| Question 1 | 3x6 = Marks 18 | Estimated time 30 Min |
|------------|----------------|------------------------|
| Answer the following questions. Be remember your answer should not exceed than 3 lines. | | |
| a) What is the difference between constructor and destructor in C++? Explain with respect to their calling order and purpose. | | |
| b) What is function overloading? What are the rules that must be followed for function overloading to work correctly? | | |
| c) What is the difference between aggregation and composition in object oriented programming? Give a simple real life example of each. | | |
| d) What is the role of the static keyword in C++? Explain static data members and static member functions with one advantage. | | |
| e) In C++, what is the difference between shallow copy and deep copy? Why is deep copy important when working with dynamic memory? | | |
| f) What is operator overloading? Which operators cannot be overloaded in C++? Give any three examples of such operators. | | |

CLO 3: Apply the basic concepts of Object Oriented Programming (class, object, attributes, data hiding, constructors, destructor, static, constant, object as argument, array of objects) to write C++ programs by using single/multiple objects.  

| Question 2 | 5*4 = Marks 20 | Estimated time 30 Min |
|------------|----------------|------------------------|
| Identify any errors in the following C++ program, correct them so that the program executes successfully, and determine its output. Do no rewrite the full code. You must highlight the error in one line. 2 marks for error identification and 3 marks for correct output. In case of no error you must indicate 'no error' on answer sheet | | |

**Part A:**  
```cpp
void funct(int* x, int* y, int*& z) {
    z = x;
    x = y;
    *x = 200;
}

int main() {
    int i = 10;
    int j = 20;
    int* p = &j;
    funct(&i, &j, p);
    cout << "i is = " << i << endl;
    cout << "j is = " << j << endl;
    cout << "p is = " << (*p) << endl;
    return 0;
}
```

**Part B:**  
```cpp
class Test {
    int A;
public:
    Test() {
        A = 0;
    }
    Test(int a) {
        A = a;
    }
    Test operator+(Test A, Test B) {
        Test temp;
        temp.A = A.A + B.A;
        return temp;
    }
    void print() {
        cout << A << " ";
    }
};

int main() {
    Test T1(10);
    Test T2(20);
    Test T3;
    T3 = T1 + T2;
    T3.print();
    return 0;
}
```

Spring 2026  
Department of Computer Science
