# 2023-final

Q 3. Design and implement a class Day that implements the day of the week in a program. The class Day should store one day, such as Sun for Sunday. The program should be able to perform the following operations on an object of type Day:

1) Set the day.
2) Print the day.
3) Return the day.
4) Return the next day.
5) Return the previous day.

NOTE: To implement the “Return the day” operation, add certain days to the current day. For example, if the current day is Monday and we add 4 days, the day to be returned is Friday. Similarly, if today is Tuesday and we add 13 days, the day to be returned is Monday.

Q 4. Implement a “Time” class in C++ with attributes: second(int), minute(int), and hour(int). The class should provide overloaded operators for addition (+) and subtraction (-). The addition (+) operator will sum the two Times and will return a new Time as a “Time object”. While the subtraction (-) operator will return the difference between two Times and will return a new Time as a “Time object”.

NOTE: Consider the hours to be in 24 hours format only.

Consider the given code for demonstration purposes.
```cpp
int main(){
    Time time1(10, 11, 22);
    Time time2(30, 12, 11);
    Time resultAdd = time1 + time2;
    resultAdd.print();
    Time resultSub = time1 - time2;
    resultSub.print();
}
```

Q 5. A company has six salespeople. Every month, they go on road trips to sell the company’s products. At the end of each month, the total sales for each salesperson, together with that salesperson’s ID and the month, is recorded in a file. At the end of each year, the manager of the company wants to see this report in the following tabular format:

**OUTPUT:**

![Annual Sales Report table](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| ID   | QT1  | QT2  | QT3  | QT4  | Total  |
|------|------|------|------|------|--------|
| 2708 | 1892 | 0    | 494  | 322  | 2708   |
| 10258| 343  | 892  | 9023 | 0    | 10258  |
| 3397 | 1395 | 1901 | 0    | 101  | 3397   |
| 10619| 893  | 892  | 8834 | 0    | 10619  |
| 5326 | 2882 | 1221 | 0    | 1223 | 5326   |
| 4705 | 893  | 0    | 392  | 3420 | 4705   |
| Total| 8298 | 4906 | 18743| 5066 |        |

Max Sale by SalesPerson: ID = 10619, Amount = $10619  
Max Sale by Quarter: Quarter = 3, Amount = $18743  
Total Salespersons Created: 6

</details>


In this report, QT1 stands for 1st quarter (Jan to March), QT2 for 2nd quarter (April to June), QT3 for 3rd quarter (July to September), and QT4 for the 4th quarter (October to December).

Object Oriented Programming

<!-- page 2 -->

Consider the following code snippet to accomplish the above task:

```cpp
class SalesQuarter {
    double salesQuarter;
};

class SalesPerson {
    int id;
    SalesQuarter salesQuarters[4];
};

class SalesReport {
    SalesPerson *salespersons[6];
};

int main() {
    SalesPerson sp1(12345, 1892.00, 0.00, 494.00, 322.00);
    SalesPerson sp2(32214, 343.00, 892.00, 9023.00, 0.00);
    SalesPerson sp3(21422, 1395.00, 1901.00, 0.00, 0.00);
    SalesPerson sp4(57173, 893.00, 892.00, 8834.00, 0.00);
    SalesPerson sp5(35864, 2882.00, 1221.00, 0.00, 1223.00);
    SalesPerson sp6(54654, 893.00, 0.00, 392.00, 3420.00);

    SalesReport report;
    report.addSalesPerson(sp1, 0);  // where 0 is the index number
    report.addSalesPerson(sp2, 1);
    report.addSalesPerson(sp3, 2);
    report.addSalesPerson(sp4, 3);
    report.addSalesPerson(sp5, 4);
    report.addSalesPerson(sp6, 5);
    report.generateReport();
    return 0;
}
```

Your task is to:

1. Complete all of the above-mentioned classes which are SalesQuarter, SalesPerson, and SalesReport.
2. Add new data members to the classes if needed.
3. Define functions in each class to perform required operations on the data members.
4. Add a variable in SalesPerson class to store the total number of Sales Persons.

Object Oriented Programming
Page 3 / 4

<!-- page 3 -->

Q 6. The following code does not follow good programming practices.
a) Rewrite the code according to good programming practices.
b) The changes must be highlighted in the form of comments in the revised code.
c) Finally, mention all those practices you have incorporated into the code.

```cpp
class shape {
private:
    int Id;
public:
    shape(int value) : Id(value) {
        cout << Id << " Constructor of Shape\n";
    }
    int getId() {
        return Id;
    }
    void Draw() {
        cout << Id << " Drawing a Shape\n";
    }
};

class traingle : public shape {
public:
    int* points = new int[3]; // Dynamically allocated array - potential memory leak
    traingle(int value) : shape(value) {
        cout << getId() << " Constructor of Triangle\n";
    }
    void Draw() {
        cout << getId() << " Drawing a Triangle\n";
    }
};

class square : public shape {
public:
    int* points = new int[4]; // Dynamically allocated array - potential memory leak
    square(int value) : shape(value) {
        cout << getId() << " Constructor of Square\n";
    }
    void Draw() {
        cout << getId() << " Drawing a Square\n";
    }
    void drawShape(shape& s) {
        s.Draw();
    }
};

int main() {
    shape sh(1);
    traingle tr(2);
    square sq(3);

    drawShape(sh);
    drawShape(tr);
    drawShape(sq);
    return 0;
}
```

**Revised Code with Good Programming Practices:**

```cpp
#include <iostream>
using namespace std;

// Base class Shape
class Shape {
private:
    int id;
public:
    // Constructor
    Shape(int value) : id(value) {
        cout << id << " Constructor of Shape\n";
    }

    // Getter for id
    int getId() const {
        return id;
    }

    // Virtual function for polymorphism
    virtual void Draw() const {
        cout << id << " Drawing a Shape\n";
    }

    // Virtual destructor to ensure proper cleanup in derived classes
    virtual ~Shape() = default;
};

// Derived class Triangle
class Triangle : public Shape {
private:
    // Use std::array or std::vector for safer memory management
    // Here, we use a fixed-size array (stack-allocated) for simplicity
    int points[3]; // No dynamic allocation, avoids memory leaks

public:
    // Constructor
    Triangle(int value) : Shape(value) {
        cout << getId() << " Constructor of Triangle\n";
    }

    // Override Draw function
    void Draw() const override {
        cout << getId() << " Drawing a Triangle\n";
    }

    // Destructor (not strictly needed here, but good practice)
    ~Triangle() = default;
};

// Derived class Square
class Square : public Shape {
private:
    int points[4]; // Stack-allocated array, avoids memory leaks

public:
    // Constructor
    Square(int value) : Shape(value) {
        cout << getId() << " Constructor of Square\n";
    }

    // Override Draw function
    void Draw() const override {
        cout << getId() << " Drawing a Square\n";
    }

    // Function to draw any shape (polymorphic behavior)
    void drawShape(const Shape& s) const {
        s.Draw(); // Uses virtual function call
    }

    // Destructor
    ~Square() = default;
};

// Main function
int main() {
    // Create objects
    Shape sh(1);
    Triangle tr(2);
    Square sq(3);

    // Use polymorphism to draw shapes
    sq.drawShape(sh); // Calls Shape::Draw
    sq.drawShape(tr); // Calls Triangle::Draw
    sq.drawShape(sq); // Calls Square::Draw

    return 0;
}
```

**Changes Highlighted in Comments:**

1. **Class Naming Convention**: Changed `shape` to `Shape` and `traingle` to `Triangle` to follow PascalCase convention for class names.
2. **Const Correctness**: Added `const` qualifiers to `getId()` and `Draw()` methods where appropriate to indicate they do not modify the object.
3. **Virtual Functions**: Made `Draw()` virtual in the base class to enable polymorphic behavior.
4. **Virtual Destructor**: Added virtual destructor in `Shape` to ensure proper cleanup of derived class objects.
5. **Memory Management**: Replaced dynamic allocation (`new int[3]`, `new int[4]`) with stack-allocated arrays (`int points[3]`, `int points[4]`) to avoid memory leaks.
6. **Function Overriding**: Used `override` keyword to explicitly indicate that `Draw()` is overriding a virtual function.
7. **Const Reference Parameter**: Changed `drawShape(shape& s)` to `drawShape(const Shape& s)` to avoid unnecessary copying and to indicate the function does not modify the parameter.
8. **Header Inclusion**: Added `#include <iostream>` and `using namespace std;` for completeness.
9. **Destructor**: Added default destructors for derived classes for consistency and good practice.
10. **Polymorphism**: Used `drawShape` to demonstrate polymorphism by calling the appropriate `Draw()` method based on the actual object type.

**Good Programming Practices Incorporated:**

1. **Proper Naming Conventions**: Classes use PascalCase, variables use camelCase.
2. **Const Correctness**: Functions that do not modify the object are marked `const`.
3. **Virtual Functions and Polymorphism**: Used to enable runtime polymorphism.
4. **Virtual Destructor**: Ensures proper cleanup of derived class objects.
5. **Avoiding Memory Leaks**: Used stack allocation instead of dynamic allocation.
6. **Use of `override` Keyword**: Improves code clarity and catches errors at compile time.
7. **Const References**: Used to avoid unnecessary copying and to indicate immutability.
8. **Proper Header Inclusion**: Included necessary headers.
9. **Code Readability and Maintainability**: Clean, well-structured code with meaningful comments.
10. **Encapsulation**: Private data members with public accessors.

<!-- page 4 -->

Q No.3: Robot Class Implementation  
(Weightage: 12.5)

- Create an abstract base class called `Robot` with the following attributes and methods:  
  - `serialNumber`: A unique identifier for each robot.  
  - `sound()`: A pure virtual function that produces a sound.  
  - `name`: A data member representing the name of the robot.  
  - `yearManufactured`: An integer representing the year the robot was manufactured.  

- Create two derived classes from the `Robot` base class:  
  - `BasicRobot`: A basic robot that produces a simple beeping sound. Implement the `sound` function accordingly.  
  - `AdvancedRobot`: An advanced robot that can produce a more complex sound. Implement the `sound` function for this class as well.  

- Implement overloaded constructors for each class to allow the user to initialize the robot’s name and year of manufacture.  

- Implement a virtual destructor in the `Robot` base class. Provide appropriate destructors for the derived classes.  

- In the `main` function, use polymorphism to create an array of pointers to `Robot` objects that can hold instances of both `BasicRobot` and `AdvancedRobot`. Iterate through the array and call the `sound` function for each robot. Observe how the correct `sound` function is called based on the actual type of the object.  

Q No.4: Implement the following UML:  
(Weightage: 10)


![UML class diagram showing PersonalInfo, PersonType, and DateType with their attributes and methods](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class PersonalInfo {
        - Name: PersonType
        - bDay: dateType
        - personId: int
        setPersonalInfo(string, string, int, int, int, int): void
        printpersonalinfo(): void
        personalInfo(string = "", string = "", int = 1, int = 1, int = 1900, int = 0)
    }

    class PersonType {
        - firstName: String
        - lastName: String
        + print(): void
        + setName(String, String): void
        + getFirstName(): String
        + getLastName(): String
        + PersonType(String = "", String = "")
    }

    class DateType {
        - dMonth: int
        - dDay: int
        - dYear: int
        + setDate(int, int, int): void
        + getDay(): int
        + getMonth(): int
        + getYear(): int
        + printDate(): void
        + dateType(int = 1, int = 1, int = 1900)
    }

    PersonalInfo "1" --* "1" PersonType : composition
    PersonalInfo "1" --* "1" DateType : composition
```

- Composition relationships are shown with filled diamonds from `PersonalInfo` to `PersonType` and `DateType`.
- All attributes and methods are preserved as printed in the diagram.
- The `PersonalInfo` class contains two composition associations, indicated by the filled diamonds and lines connecting to `PersonType` and `DateType`.

</details>
