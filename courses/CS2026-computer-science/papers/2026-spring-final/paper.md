# 2026-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

(iii) When this laptop is sold, delete the laptop object. This should automatically decrement the total inventory count by one to reflect the sale. Print out the total number of laptops remaining in the inventory. [1 marks]  

(iv) Subsequently, add a new laptop to the inventory by creating a new laptop object. This should automatically increment the total inventory count. You may choose any appropriate sample data for this new laptop. [1 marks]  

(v) Note that there are no getter or setter functions in the class, and your program must take care of proper memory management.  
Write the complete Laptop class definition and the main() function.  
CLO 4: Use the concepts of operator overloading, inheritance, aggregation, friend function, virtual function and polymorphism to write C++ programs.  

| Question 4 | Marks = 15 | Estimated time 30 Min |
|------------|------------|------------------------|
| You are tasked to develop a Railway Reservation System for a national railway network that offers multiple travel classes, including economy, business, and luxury compartments. <br> a) Start by designing a base class named “Train” that includes common attributes shared by all trains, such as train number, train name, departure station, arrival station, departure time, arrival time, and ticket fare. Then, create three derived classes: EconomyTrain, BusinessTrain, and LuxuryTrain, all inheriting from the Train class. Each derived class should include additional attributes specific to its category, such as seating arrangements, onboard facilities, meal services, and passenger capacity. <br> b) Ensure that each derived class also includes unique features relevant to its type. For example: Business trains may offer reclining seats, Wi-Fi, and complimentary refreshments. Luxury trains may provide private cabins, premium dining, entertainment systems, and VIP waiting lounge access. <br> c) Enhance the ticketing system by implementing operator overloading for fare calculations within the Train class. Create three overloaded operators: One operator that applies a 45% luxury tax for premium railway routes and luxury compartments. Another operator that applies a 18% service tax for business class travel. A third operator that returns the final ticket amount after tax, ensuring transparent pricing for passengers. <br> Note: Full credit will be awarded to those student who fulfill the basic necessities on inheritance | | |

| Question 5 | 8 + 12=20 Marks | Estimated time 30 Min |
|------------|------------------|------------------------|
| Part A <br> Complete the implementation so that the code given in the main() function works. Make sure to implement all required functions and overload the necessary operators. | | |

```cpp
private:
    int* units;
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
```

```cpp
int main() {
    ElectricityBill b1(3); // creates object with integer array of size 3 and initializes with 0
    ElectricityBill b2;    // creates object with integer array of size 0

    b1[0] = 120; // assigns 120 units at index 0
    b1[2] = 300; // assigns 300 units at index 2
}
```

Spring 2026  
Department of Computer Science
