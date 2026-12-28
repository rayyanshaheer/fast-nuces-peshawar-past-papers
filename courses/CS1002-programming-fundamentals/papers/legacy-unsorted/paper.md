# legacy-unsorted

Q. 3 (10 points)  
Write a class that contains two class data members `numBorn` and `numLiving`. The value of `numBorn` should be equal to the number of objects of the class that have been instantiated. The value of `numLiving` should be equal to the total number of objects in existence currently (i.e., the objects that have been constructed but not yet destructed.)

Q. 4 (15 points)  
(Package Inheritance Hierarchy) Package-delivery services, such as FedEx®, DHL® and UPS®, offer a number of different shipping options, each with specific costs associated. Create an inheritance hierarchy to represent various types of packages. Use `Package` as the base class of the hierarchy, then include classes `TwoDayPackage` and `OvernightPackage` that derive from `Package`. Base class `Package` should include data members representing the name, address, city, state and ZIP code for both the sender and the recipient of the package, in addition to data members that store the weight (in ounces) and cost per ounce to ship the package. `Package`'s constructor should initialize these data members. Ensure that the weight and cost per ounce contain positive values. `Package` should provide a public member function `calculateCost` that returns a double indicating the cost associated with shipping the package. `Package`'s `calculateCost` function should determine the cost by multiplying the weight by the cost per ounce. Derived class `TwoDayPackage` should inherit the functionality of base class `Package`, but also include a data member that represents a flat fee that the shipping company charges for two-day-delivery service. `TwoDayPackage`'s constructor should receive a value to initialize this data member. `TwoDayPackage` should redefine member function `calculateCost` so that it computes the shipping cost by adding the flat fee to the weight-based cost calculated by base class `Package`'s `calculateCost` function. Class `OvernightPackage` should inherit directly from class `Package` and contain an additional data member representing an additional fee per ounce charged for overnight-delivery service. `OvernightPackage` should redefine member function `calculateCost` so that it adds the additional fee per ounce to the standard cost per ounce before calculating the shipping cost. Write a test program that creates objects of each type of `Package` and tests member function `calculateCost`.

3

<!-- page 2 -->

Q.1 Mark the following statements as true or false. (10 points)

a) A class can have more than one destructor.  

a. True  

b. False  

b) Both constructor and destructor can have parameters.  

a. True  

b. False  

c) The function member (method) of a class must be public.  

a. True  

b. False  

d) Both inheritance and composition are same.  

a. True  

b. False  

e) If a base class has a parameterized constructor but no default constructor, then derived class objects cannot be instanced unless the derived class constructor explicitly calls one of the base class constructors.  

a. True  

b. False  

f) In C++, pointer is a reserved word.  

a. True  

b. False  

g) In C++ pointer variables are declared using the reserved word pointer.  

a. True  

b. False  

h) A private member of class becomes public member of child class after public inheritance.  

a. True  

b. False  

i) delete p; deletes the pointer p.  

a. True  

b. False  

j) When access specifier is not mentioned during inheritance i.e. class A:B{}; then it is considered as private inheritance.  

a. True  

b. False

<!-- page 3 -->

# CS104: Computer Programming

## Lab#01 Tasks

---

### Q1: Write a simple program which takes three numbers from you as an input and then allow you to apply following operations on them

- I. Calculate sum  
- II. Calculate average of these numbers  
- III. Multiply these numbers  
- Show the results on screen  

**Sample**

```text
Input 1st number: 10
Input 2nd number: 20
Input 3rd number: 30
Select any option
1: Sum
2: Average
3: Multiply

Let's assume that user has selected: 1
Sum = 10 + 20 + 30 = 60
```

---

### Q2: Write a program in C++ which contains the pocket money of six children. Add these amounts and calculates an average out of it.

**Sample program**

```text
Pocket money of 1st child: 10
Pocket money of 2nd child: 20.2
.
.
Up to so on
Average of all amounts: 5
```
