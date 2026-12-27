# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Object Oriented Programming (CS1004)  
Final - Exam  
Date: December 15 2025  
Course Instructor(s)  
M. Zulqarnain  

Total Time (Hrs.): 3  
Total Marks: 100  
Total Questions: 6  

Roll No  
Section  
Student Signature  


Attempt all the questions.  

**CLO : 1. Demonstrate the basic concepts of OOP.**  

| Question 1 | 3*6 = Marks 18 | Estimated time 30 Min |
|------------|----------------|------------------------|

Answer the following questions. Be remember your answer should not exceed than 6 lines.  

a) Explain the purpose of using templates in C++. How do function templates and class templates improve code reusability?  

b) What is abstract class? How many objects of abstract class are instantiated.  

c) What type of data member can be accessed using the class name if no object of that class is created? What will happen if all the data members are declared as private? Explain how such members can be accessed in that case.  

d) what are the conditions that are necessary for polymorphism.  

e) In Standard Template Library (STL), both vector and list are sequence containers, but they are different in how they store and manage data. Write three differences  

f) Explain how the this pointer is used in member function operator overloading. In an expression such as e1 + e2, what does this represent? What is e1 called, and how is e2 treated?  

**CLO : 4. Apply good programming practices**  

| Question 2 | 5.5*4 = Marks 22 | Estimated time 30 Min |
|------------|------------------|------------------------|

Identify any errors in the following C++ program, correct them so that the program executes successfully, and determine its output.  
(No need to rewrite the full code.) You must highlight the error in one line.  
(2.5 marks for error identification and 3 marks for correct output)  
For part C marks will be given on the basis of code completion (only write the missing portion).  

| Part A: | Part B: |
|---------|---------|
| #include <iostream> <br> using namespace std; <br> class A { <br> public: | #include <iostream> <br> using namespace std; <br> class A { <br> int a; |

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

| void x() { cout << "A:x\n"; } | public: |
| --- | --- |
| virtual void y() { cout << "A:y\n"; } | A() : a(10) {} |
| virtual ~A() { cout << "A's virtual destructor\n"; } | int getVal() { return a; } |
| }; | ~A() { cout << 'A'; } |
| class B : public A { | }; |
| public: | class B : public A { |
| void x() { cout << "B:x\n"; } | int b; |
| void y() override { cout << "B:y\n"; } | public: |
| ~B() { cout << "B's virtual destructor\n"; } | B() : b(15) {} |
| }; | int getVal() { return b; } |
| int main() { | ~B() { cout << 'B'; } |
| B b; | }; |
| A *ap = &b; | class C : public A { |
| B *bp = &b; | int c; |
| B *bobj = new A; | public: |
| b.x(); | C() : c(20) {} |
| b.y(); | virtual int getVal() { return c; } |
| bp->x(); | ~C() { cout << 'C'; } |
| bp->y(); | }; |
| ap->x(); | int main() { |
| ap->y(); | A* ptrA = new B; |
| return 0; | cout << ptrA->getVal() << endl; |
| } | ptrA = new C; |
| | cout << ptrA->getVal() << endl; |
| | return 0; |
| | } |

| **Part C :** | **Part D :** |
| --- | --- |
| #include <iostream> | #include <iostream> |
| using namespace std; | using namespace std; |
| class Employee { | template<class T> |
| int eID; | void PrintSum(T a, T b) |
| double salary; | { |
| public: | cout << a + b; |
| // Constructor with default arguments | } |
| Employee(int id = 0, double sal = 0.0) : eID(id), salary(sal) { | template<class T, class U> |
| cout << "constructor called" << endl; | void PrintSum(T a, U b) |
| }; | { |
| double getSalary() { | cout << a + b; |
| return salary; | } |
| } | int main() |
| | { |
| | int a = 2, b = 7; |

Fall 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

//Add the required function here so that we  
will use in overloading. Write on answer sheet  
};  

//Overload the required operator using pure  
non member function write code on answer  
sheet  

int main(){  
    Employee e1(1, 100000);  
    Employee e2(2, 150000);  
    Employee e3(2, 250000);  
    Employee e4 = e1 + e3;  
    cout << "salary after overloading (+) " <<  
    e4.getSalary() << endl;  
    return 0;  
}  

double c = 1.25, d = 2.25;  
PrintSum(a, b);  
cout << endl;  
PrintSum(c, d);  
cout << endl;  
PrintSum(a, c);  
cout << endl;  
PrintSum(c, a);  
cout << endl;  
PrintSum(10, 9);  
cout << endl;  
return 0;  
}  

---

CLO :3. Model an algorithmic solution for a given problem using OOP  

| Question 3 | 3+7=10 Marks | Estimated time 25 Min |
|------------|--------------|-----------------------|
| **Note: Hard fixing values in function in not allowed for all question.** | | |

There are two ways to represent a point on a plane: **Polar coordinates** and **Cartesian coordinates**.  
A point in the Polar system is represented by a radius ($r$) and an angle ($\theta$), whereas in the Cartesian system it is represented by $x$ and $y$.  

To convert a Polar point ($r, \theta$) into Cartesian form, use the formulas:  
$$
x = r \cdot \cos(\theta)
$$  
$$
y = r \cdot \sin(\theta)
$$  

You are required to create two classes: **Polar** and **Cartesian**.  
Both classes must have **private** data members according to their respective coordinate representations, and **no getter functions** should be included.  
Write C++ code that converts one object into the other.  

---

| Question 4 | Marks = 15 | Estimated time 30 Min |
|------------|------------|-----------------------|

Imagine a publishing company that markets both books and audiocassette versions of its works. Create a class **Publication** that stores the title (string), and price (float) of a publication. From this class derive two classes: **Book**, which adds a page count (int), and **Tape**, which adds a playing time in minutes (float). Each of these three classes should have a `getdata()` function to get its data from the user at the keyboard, and a `putdata()` function to display its data. Moreover, ensure these classes support polymorphism. Now write a main function that creates an array of pointers to publication of size 5. In a loop, ask the user for data about a particular book or tape (complete information), and use `new` to create an object of type of Book or Tape to hold the data. Put the pointer to the object in the array. When the user has finished entering  

Fall 2025  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

the data for all books and tapes, display the resulting data for all books and tapes Entered, using a for loop  
and a single statement such as:  
Pubarray[i] -> putdata();  
To display the data from each object in the array.  

CLO :2 Apply OOP concepts to computing problems for the related program.  

| Question 5 | 10+ 10 = 20 Marks | Estimated time 25 Min |  
|------------|---------------------|------------------------|  

Part A  
Complete the implementation so that the code given in the main() function works. Make sure to implement all required functions and overload the necessary operators.  

```cpp
private:
    int* data;
    int size;
public:
    someData() {
        // complete the required code
    }

    someData(int s) {
        // complete the required code
        // overload the required operators
    }
};
int main() {
    someData d1(3); // creates object with integer array of size 3 and initializes with 0
    someData d3;    // creates object with integer array of size 0

    d1[0] = 4;      // assigns 4 at index 0 of d1 object's integer array
    d1[2] = 45;     // assigns 45 at index 2 of d1 object's integer array
}
```  

Part B  
You are given the following main() function. Your task is to complete the code by writing the class definition. The class contains only one data member named number and requires certain operators to be overloaded so that the provided main() function works correctly.  

```cpp
int main() {
    Score s1, s2;
    cin >> s1 >> s2;

    Score s3 = s1 + s2;
    ++s3;

    cout << s3 << endl;
}
```  

Fall 2025  
Department of Computer Science

<!-- page 5 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

```cpp
if (!s3) {
    cout << "Score is zero." << endl;
} else {
    cout << "Non zero score." << endl;
}
return 0;
}
```

**CLO :4. Apply good programming practices**

| Question 6 | 15 Marks | Estimated time 30 Min |
|------------|----------|-----------------------|

You are tasked to design a geospatial program in C++, that represents a rectangular plot of land using a composition relationship. The user will define the plot by entering the coordinates of the four corners in order bottom left, bottom right, top right, and top left. The Plot object should be created in such a way that it internally creates four Point objects, one for each corner. After the Plot creates these points, it calculates the length and width of the land using the Euclidean distance formula. The distance between the bottom-left and bottom-right corners gives the length, while the distance between the bottom-left and top-left corners gives the width. Once these dimensions are computed, the Plot calculates the total area of the land by multiplying the length and width. The program also displays the coordinates of all four corners so the user can verify that the points were entered correctly and that the rectangular plot is accurately represented.

Euclidean distance formula between two points is  
$$ D(p1, p2) = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} $$

Fall 2025  
Department of Computer Science

<!-- page 6 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

Program: BCS  
Semester: Fall-2023  
Time Allowed: 03 hour  
Course: CS1004-Object Oriented Programming  

Examination: Final  
Total Marks: 70 Weightage: 40  
Date: 16th Dec 2023  
Instructor Name: Dr. Bahar Ali, Mr. Usman Wajid  

---

**NOTE:** Attempt all questions.

---

## [CLO 1] (marks 20)

**Q 1.** Write the short answers to the following:

1) Is it possible to directly access the private data of members outside the class? Facilitate your answer with a small C++ program. // NOTE: do not use setter or getter functions.

2) What is the difference between a friend class and an abstract class?

3) Discuss the behavior and scope of static variables in procedural programming and object-oriented programming.

4) Discuss the purpose of operator overloading in object-oriented programming.

5) Discuss the cases where the scope resolution operator is used in C++.

**NOTE:** The answer should not be more than five lines.

---

## [CLO 2] (marks 10)

**Q 2.** Complete the classes based on the following code snippet and respective output.  
// NOTE: use inheritance and composition (if required)

```cpp
class Person {
protected:
    string name;
    int age;
};

class Teacher {
    string subject;
};

class Student {
    int studentID;
};

class Department {
    string name;
};
```

```cpp
int main() {
    Department objCS("Computer Science");
    Department objMath("Mathematics");

    Teacher prof1("John Doe", 40, "Computer Networks");
    Teacher prof2("Jane Smith", 35, "Calculus");

    Student student1("Alice Johnson", 20, 12345);
    Student student2("Bob Williams", 22, 67890);

    objCS.addTeacher(&prof1);
    objMath.addTeacher(&prof2);

    objCS.addStudent(&student1);
    objMath.addStudent(&student2);

    objCS.displayInfo();
    cout << endl;
    objMath.displayInfo();
}
```

**Output:**
```
Department: Computer Science
Teachers:
Name: John Doe, Age: 40
Subject: Computer Networks
Students:
Name: Alice Johnson, Age: 20
Student ID: 12345

Department: Mathematics
Teachers:
Name: Jane Smith, Age: 35
Subject: Calculus
Students:
Name: Bob Williams, Age: 22
Student ID: 67890
```

---

Page 1 / 4
