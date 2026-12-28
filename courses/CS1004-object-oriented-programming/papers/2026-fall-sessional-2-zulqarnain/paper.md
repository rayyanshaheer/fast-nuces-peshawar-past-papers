# 2026-fall

# National University of Computer and Emerging Sciences
Peshawar Campus

```cpp
protected:
    Base() {
        cout << "Base constructor" << endl;
    }
    void show() {
        cout << "In class Base show" << endl;
    }
    void access() {
        show();
    }
};
class Derived : Base {
public:
    Derived() {
        cout << "Derived constructor" << endl;
    }
    void access() {
        Base::access();
    }
};
class NDerived : public Derived {
public:
    NDerived() {
        cout << "NDerived constructor" << endl;
    }
};
int main() {
    NDerived obj;
    obj.access();
    return 0;
}
```

```cpp
class Counter {
public:
    static int count;
    Counter() {
        cout << count++ << endl;
    }
    Counter(int x) {
        count = x;
        cout << count + 2 << endl;
    }
    static void update() {
        count = 8;
    }
    Counter(const Counter& obj) {
        count += 3;
        cout << count << endl;
    }
    ~Counter() {
        cout << --count << " ";
    }
};
int Counter::count = 2;
void display(Counter obj) {
    cout << obj.count + 1 << endl;
    obj.update();
}
int main() {
    Counter a(6), b;
    display(a);
    return 0;
}
```

---

**CLO :3 Apply the basic concepts of Object Oriented Programming (class, object, attributes, data hiding, constructors, destructor, static, constant, object as argument, array of objects) to write C++ programs by using single/multiple objects.**

| Question 3 | 10 Marks | Estimated time 20 Min |
|------------|----------|------------------------|
| Create a class Student having data members name, rollNo, and marks. Declare a data member to keep track of the total number of students created. Implement a constructor to initialize student information and update the total count whenever a new student object is created. Define a constant member function display() to display the student's information without modifying any data members. In the main() function, dynamically create an array of three Student objects, initialize their information, display the details of all students, and release the allocated memory. Once a roll number is assigned to a student, it must not be changed. | | |

**CLO4: Use the concepts of operator overloading, inheritance, aggregation, friend function, virtual function and polymorphism to write C++ programs.**

| Question 4 | Marks = 20 | Estimated time 30 Min |
|------------|------------|------------------------|
| Consider a Photo studio company that provides professional photography services. To target the skills required in different domains, the company hires several kinds of photographers such as 1) Product Photographer, 2) Art Photographer, and 3) Fashion Photographer. To design and implement this system, implement 3 Classes (as shown in below Figure) which represent the specific photographer type as mentioned above, and the 4th Class (named | | |

FALL 2026 Department of Computer Science Page 2 of 4

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

| int main() {  
  Home r1, r2(3);  
  Home *obj = &r2;  
  Home r3(obj, 8);  
  r3.XYZ() = r1;  
  r3.display();  

  return 0;  
} | int main() {  
  integer a(10);  
  a.show();  
  integer::set(20);  
  integer::showCount();  
  return 0;  
} |  
| Part C:  
#include <iostream>  
#include <stdlib.h>  
using namespace std;  

class Sample {  
public:  
  static int A;  

  Sample() {  
    A++;  
  }  
};  

int Sample::A = 0;  

int main() {  
  Sample S1, S2;  

  new Sample();  

  cout << Sample::A;  

  return 0;  
} | Part D:  
#include <iostream>  
using namespace std;  
class XYZ {  
  int x, y;  
  const int z;  

public:  
  XYZ() : x(1), y(2), z(9) {  
    x = 0;  
    y = 0;  
    z = 0;  
  }  

  void display() {  
    cout << x << y << z;  
  }  
};  

int main() {  
  XYZ xyz;  
  xyz.display();  
  return 0;  
} |

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

**CLO 3: Apply the basic concepts of Object Oriented Programming (class, object, attributes, data hiding, constructors, destructor, static, constant, object as argument, array of objects) to write C++ programs**

| Question 2 | 10 Marks | Estimated time 20 Min |
|------------|----------|-----------------------|

A software company wants to develop a performance monitoring system in which a manager can check the progress of employees working on different projects. Each employee has private information, including employee ID, name, project name, and percentage of tasks completed. For security reasons, this information cannot be accessed directly by other classes. Write a C++ program that creates an Employee class to store and initialize the employee's information. Create a Manager class with a member function `viewEmployeeProgress()` that displays all the employee details and reports whether the employee has completed at least 75% of the assigned tasks. In the `main()` function, create an employee object with employee ID 101, project name "Website Development", and progress 80%, then use a manager object to display the employee's information and progress status. You are not allowed to use inheritance.

**CLO4: Use the concepts of operator overloading, inheritance, aggregation, friend function, virtual function and polymorphism to write C++ programs.**

| Question 3 | 5+5+5+5=20 Marks | Estimated time 20 Min |
|------------|------------------|-----------------------|

A university is developing a system to manage faculty members and research students working on research projects. The system stores common information about each person, including their ID and name. Faculty members have additional information, including their designation and monthly salary, while students have a degree program and research progress percentage. A research assistant performs both faculty-related and student-related roles and also has a research project title and weekly working hours.

Write a C++ program to implement this system using an appropriate inheritance structure. Use parameterized constructors to initialize all data members. Implement a member function `displayDetails()` to display the person's ID, name, designation, monthly salary, degree program, research progress, project title, and weekly working hours. Also, implement a member function `checkProgress()` that displays "Research Progress Satisfactory" if the research progress is at least 80%; otherwise, it displays "Research Progress Needs Improvement". Ensure that the common information of a person is not duplicated when creating an object of the ResearchAssistant class.

<!-- page 4 -->

**National University of Computer and Emerging Sciences**  
**Peshawar Campus**

---

**Object Oriented Programming (CS1004)**  
**Sessional 2 - Exam**  
**Date:** October 29 2026  
**Course Instructor(s):** M. Zulqarnain  
**Total Time (Hrs.):** 1  
**Total Marks:** 50  
**Total Questions:** 3  

---


---

**Attempt all the questions.**

**CLO : 2. Apply OOP concepts to computing problems for the related program.**

---

| Question 1 | 5*4 = 20 Marks | Estimated time 20 Min |
|------------|----------------|------------------------|
| Write the output for Part A Part C Part D. | | |

---

**Part A**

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

---

**Part B**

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
    static void set(int ii) {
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
