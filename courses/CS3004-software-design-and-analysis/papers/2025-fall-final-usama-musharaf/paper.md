# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Software Design & Analysis Final Exam  
(CS3004)  
Date: January 1st 2026  
Course Instructor(s)  
Usama Musharaf  

Total Time (Hrs): 3  
Total Marks: 80  
Total Questions: 8  

Roll No  
Section  
Student Signature  

Attempt all the questions.  

CLO 1: Understand the role of design and its major activities within the software development process.  

Q1: Differentiate between waterfall and incremental process model in the context of different aspects as given below in the table. [Marks 05]  

| Key Differences | Waterfall | Incremental |
|-----------------|-----------|-------------|
| Aspect          |           |             |
| Flexibility     |           |             |
| Risk            |           |             |
| Customer Involvement |     |             |
| Time to Market  |           |             |
| Cost            |           |             |

Q2: A software company is developing an e-commerce platform that supports thousands of concurrent users. The system includes services for user authentication, product catalog, order processing, inventory management, and reporting. Initially, the development team focused mainly on delivering functional features quickly.  

After deployment, the system started facing several issues:  

- Security vulnerabilities leading to unauthorized access attempts  
- Difficulty in modifying the system to introduce new discount strategies  

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

- Occasional system downtime during peak traffic  
- Increased maintenance effort due to tightly coupled components  

The organization is now reassessing its Software Development Life Cycle (SDLC) practices to better handle quality attributes.  

**Your Task:**  
Identify the key *quality attributes* relevant to this system. For each attribute, specify which SDLC phases they should primarily have been addressed in and justify your choices.  

[Marks 05]  

---

**CLO 2: Apply and use UML to develop an analysis model based on requirement specifications.**  

**Q3:** Based on your experience with any online shopping store, from a software engineering and requirements analysis perspective, consider the following two stakeholders:  
- Customer  
- Store Administrator  

**Your Task:**  
Draw a *Use Case Diagram* for the online shopping system that represents the interaction of above two stakeholders with the system. [Marks 10]  

---

**CLO 3: Apply and use different UML notations for software design reflecting implementation details.**  

**Q4:** An online shopping store allows customers to place orders. Each order goes through multiple states during its lifecycle, such as *New*, *Dispatched*, *Shipped*, and *Delivered*. Initially, the system was designed using conditional logic (if-else / switch) inside the *Order* class to handle order behavior for different states. [Marks 10].  

**Your Task:**  
- Identify the problems with handling all order behaviors in a single class.  
- Provide your solution as a *class diagram*. You do not need to add functions, just draw the static structure. Write a few lines explaining your design and justify how it addresses the problems you identified.  

Fall 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO 4: Implement the design model using an object oriented programming language.**

**Q5: A bank has a loan approval system where loan requests are processed based on the requested amount. Different authorities are responsible for approving loans of different ranges: [Marks 15]**

- Loan Officer – approves loans up to $10,000  
- Branch Manager – approves loans from $10,001 to $50,000  
- Regional Director – approves loans above $50,000  

The system should pass the loan request along a chain of approvers until it reaches the correct authority.

**Your Task:**

Implement the **Chain of Responsibility** pattern in **JAVA** for the bank loan approval workflow. Each approver should check if they can approve the loan; if not, pass it to the next approver in the chain.

---

**CLO 5: Apply various design principles and patterns to improve the quality of software design.**

**Q6: Suppose you are developing a Report Generation System for a University Management System, where different departments generate reports for both academic and administrative purposes. The system is required to support multiple report types, including Student Performance Reports, Attendance Reports, and Fee Collection Reports, as well as multiple output formats such as PDF, Excel, and HTML. [Marks 10]**

**REQUIREMENTS:** The system should be flexible enough to accommodate future requirements, such as the addition of new report types like Research Publication Reports and new output formats like CSV or JSON. To ensure maintainability and scalability, report types must not be tightly coupled with output formats. This means that adding a new report type should not require any modifications to the existing format-related code, and introducing a new output format should not require changes to existing report classes.

**Your Task:**

a) Identify the **design problem** that would occur if only inheritance were used to combine report types and output formats in classes as given on next page:

---

Fall 2025  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

- PerformanceReportPdf, AttendanceReportPdf, FeeReportPdf  
- PerformanceReportHtml, AttendanceReportHtml, FeeReportHtml  

b) Use the most suitable **design pattern** to solve this problem and justify your answer. Also draw a **class diagram** showing only the structure of the solution.  

**Note:** No need to add functions in the class diagram.  

**Q7:** An E-commerce system processes payments using Credit Card and Debit Card as shown in the given code snippet: [Marks 10]  

```java
public class OrderService {
    public void processOrder(String paymentType, double amount) {
        if (paymentType.equals("CREDIT")) {
            CreditCardPayment creditCardPayment = new CreditCardPayment();
            creditCardPayment.pay(amount);
        } else if (paymentType.equals("DEBIT")) {
            DebitCardPayment debitCardPayment = new DebitCardPayment();
            debitCardPayment.pay(amount);
        }
    }
}
```

```java
public class CreditCardPayment {
    public void pay(double amount) {
        System.out.println("Paid " + amount + " using Credit Card");
    }
}

public class DebitCardPayment {
    public void pay(double amount) {
        System.out.println("Paid " + amount + " using Debit Card");
    }
}
```

The `OrderService` directly calls `CreditCardPayment` and `DebitCardPayment` classes which shows tight coupling. Adding new payment methods (PayPal, Crypto) requires modifying `OrderService` class.  

**Your task is:**  
To convert this high coupling to low coupling. Re-write the code according to your solution.  

**Hint (SOLID Principles).**  

Fall 2025  
Department of Computer Science

<!-- page 5 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

Q8: An e-commerce system is responsible for processing customer orders by performing several operations. These operations include calculating the total price of an order, applying applicable discounts, processing payments, and sending notifications to customers after successful order placement and save order in database. However, a developer has implemented all of these responsibilities within a single codebase as shown in the code snippet. [Marks 15]

```java
class OrderService {
    public void processOrder(String paymentType, double amount) {
        // Calculate discount
        if (amount > 1000) {
            amount = amount * 0.9;
        }

        // Process payment
        if (paymentType.equals("CARD")) {
            System.out.println("Processing card payment");
        }
        else if (paymentType.equals("PAYPAL")) {
            System.out.println("Processing PayPal payment");
        }

        // Send notification
        System.out.println("Sending order confirmation email");

        // Save order
        System.out.println("Saving order to database");
    }
}
```

Your task is:
a) Identify violations of SOLID principles in the above code.
b) Design a solution (class diagram) without violating SOLID principles.
c) Draw a sequence diagram showing complete process of placing an order.

Note: Class diagram should have functions and proper relationships (association, aggregation, composition, inheritance if any)

Fall 2025 Department of Computer Science Page 5 of 5
