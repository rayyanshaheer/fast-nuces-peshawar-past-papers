# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Object Oriented Programming (CS1004)  
**Final - Exam**  

Date: December 14 2026  
Course Instructor(s): M. Zulqarnain  

Total Time (Hrs.): 3  
Total Marks: 100  
Total Questions: 6  


---


## Attempt all the questions.  

### CLO : 1. Demonstrate the basic concepts of OOP.  

| Question 1 | 3*6 = Marks 18 | Estimated time 30 Min |  
|------------|----------------|------------------------|  
| Answer the following questions. Be remember your answer should not exceed than 6 lines. | | |  

a) Does composition imply ownership? How is it different from aggregation in terms of lifetime?  
b) What will happen if a subclass does not implement all abstract methods of its abstract superclass?  
c) Can a class be both abstract and concrete at the same time? Justify your answer.  
d) What is abstract class. How many objects of abstract class are instantiated.  
e) What are the two conditions that is necessary to achieve run time polymorphism?  
f) What are the possible solutions for the problem arising due to overloading + operator if we want to add `sum = Clerk + Driver + Secretary` using `double operator+ (Employee& emp);`  

### CLO2 : Apply OOP concepts to computing problem for related problems.  

| Question 2 | 5*4 = Marks 20 | Estimated time 30 Min |  
|------------|----------------|------------------------|  

| Part A : | Part B : |  
|----------|----------|  

| ```cpp  
int main() {  
    int arr[] = {10, -4, 7, 12, 5, 9, 3, 15, 6};  
    int* ptr;  
    ptr = arr;  
    arr[2] += 20;  
    cout << "First: " << *ptr << endl;  
    *ptr += 5;  
    ptr += 2;  
    cout << "Second: " << ++(*ptr) << endl;  
    ptr++;  
    cout << "Third: " << ptr[1] << endl;  
    ptr -= 2;  
    cout << "Fourth: " << *(ptr + 3) * 2 << endl;  
    return 0;  
}  
``` | ```cpp  
int* calculate(int* ptr) {  
    int a = 12;  
    int** p2 = &ptr;  
    *(*p2) = a - 4;  
    return *p2;  
}  
int main() {  
    int num = 20;  
    int* p = &num;  
    int* q = calculate(p);  
    *q += 3;  
    cout << (*p) + (*q);  
    return 0;  
}  
``` |  

| Part C : | Part D : |  
|----------|----------|  

| ```cpp  
class Base {  
``` | |  

FALL 2026  
Department of Computer Science

<!-- page 2 -->

# National University of Computer and Emerging Sciences
## Peshawar Campus

“Photographer”) an abstract class representing a collection of common attributes and function related to all the other 3 concrete classes.

The **Photographer** class should contain **name** and **remuneration** (a double type value for storing *earnings*). Moreover, the functions provided by the Photographer class are **getName** (returns name of the photographer), **calRemuneration** (calculates the remuneration and stores into remuneration data-item), **getRemuneration** (returns the remuneration value), and a parameterized constructor.

The **ProductPhotographer** class (a kind of Photographer) contains the attributes **productType** (name of a product) and **nProducts** (the number of products for which the photography services was done). Moreover, the class provides its own implementation of **calRemuneration** and **getRemuneration** functions and a parameterized constructor. The remuneration of a product photographer is calculated using 3000 Rs per product.

The **ArtPhotographer** class (a kind of Photographer) contains attributes **artType** (name of the art type) and **nHours** (number of hours the photography services was provided). Moreover, the class provides its own implementation of **calRemuneration** and **getRemuneration** functions, and a parameterized constructor. The art photographer charges for his services at the rate of 1800 Rs per hour.

The **FashionPhotographer** class (a kind of ProductPhotographer and ArtPhotographer) provides its own implementation of **calRemuneration** and **getRemuneration** functions, and a parameterized constructor. The fashion photographer charges for his services using 1000 Rs per hour plus 2000 Rs per product.


![UML class diagram showing abstract class Photographer with protected attributes name and remuneration, and public methods getName, calRemuneration (pure virtual), getRemuneration (pure virtual), and constructor. ProductPhotographer and ArtPhotographer inherit from Photographer, each with their own protected attributes and public methods. FashionPhotographer inherits from both ProductPhotographer and ArtPhotographer, with its own constructor and methods.](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class Photographer {
        <<abstract>>
        # string name
        # double Remuneration
        + getName()
        + calRemuneration() : =0
        + getRemuneration() : =0
        + Photographer(string)
    }

    class ArtPhotographer {
        # string artType
        # int nHours
        + calRemuneration()
        + getRemuneration()
        + ArtPhotographer(string, string, int)
    }

    class FashionPhotographer {
        + calRemuneration()
        + getRemuneration()
        + FashionPhotographer(string, string, int, string, int)
    }

    Photographer <|-- ArtPhotographer
    ArtPhotographer <|-- FashionPhotographer
```

- The diagram shows an inheritance hierarchy: `Photographer` is an abstract base class, `ArtPhotographer` inherits from it, and `FashionPhotographer` inherits from `ArtPhotographer`.
- The `Photographer` class has two pure virtual methods (`calRemuneration`, `getRemuneration`) indicated by `: =0`.
- The `FashionPhotographer` constructor takes five parameters, suggesting it inherits from two classes (though only one parent is shown in the diagram; the other parent, `ProductPhotographer`, is partially cut off).
- The diagram is incomplete as the `ProductPhotographer` class is partially visible on the left, and the full structure of multiple inheritance is not fully rendered.

</details>


**Hint:** You need to pass the parameters accordingly # indicates protected data members, + public data member/methods and – indicates private data members.

**The sample output is**
Product Photographer: Ali, Remuneration: Rs 12000  
Art Photographer: Sara, Remuneration: Rs 9000  
Fashion Photographer: Zara, Remuneration: Rs 18000

| Question 5 | 10+10=20 Marks | Estimated time 30 Min |
|------------|----------------|------------------------|
| **Part A** |                |                        |

Complete the implementation so that the code given in the main() function works. Make sure to implement all required functions and overload the necessary operators.

```
private:
    int* units;
```

FALL 2026 Department of Computer Science Page 3 of 4

<!-- page 3 -->

# National University of Computer and Emerging Sciences
Peshawar Campus

```cpp
int size;
public:
ElectricityBill() {
    // complete the required code
}
ElectricityBill(int s) {
    // complete the required code
}
// overload the required operators
};
int main() {
    ElectricityBill b1(3); // creates object with integer array of size 3 and initializes with 0
    ElectricityBill b2;    // creates object with integer array of size 0
    b1[0] = 120;           // assigns 120 units at index 0
    b1[2] = 300;           // assigns 300 units at index 2
}
```

## Part B

You are given the following `main()` function: Complete the code by writing the class definition of this code. The class contains only one integer data member named as “value” and requires certain operators to be overloaded.

```cpp
int main() {
    Score s1, s2;
    cin >> s1 >> s2;
    Score s3 = s1 + s2;
    ++s3;
    cout << s3 << endl;
    if (!s3) {
        cout << "Score is zero." << endl;
    } else {
        cout << "Non zero score." << endl;
    }
    return 0;
}
```

| Question 6 | 12 Marks | Estimated time 25 Min |
|------------|----------|-----------------------|
| An automated University Library Management System is being implemented at a campus. You are required to design three classes for this system: **Library**, **Book**, and **Student**. Students borrow books from the university library using their student ID cards. The **Book** class maintains information about books available in the library, while the **Student** class stores student information, including their name and student ID. The **Library** class maintains a record of all books issued to students. Each time a student borrows a book, the `issueBook()` function of the **Library** class is called to store the record of the issued book along with the student's information. Identify the relationship between all three classes and implement them accordingly. You may define appropriate data members and functions as needed. | | |

FALL 2026 Department of Computer Science Page 4 of 4

<!-- page 4 -->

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
