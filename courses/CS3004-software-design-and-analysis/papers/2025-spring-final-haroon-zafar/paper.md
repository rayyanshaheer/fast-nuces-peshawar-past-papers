# 2025-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus

Software Design and Architecture  
(SE2002, SE2004)

Final Exam  
Total Time (Hrs): 3  
Total Marks: 65  
Total Questions: 7

Date: May 29th 2025  
Course Instructor(s): Mr. Haroon Zafar

Roll No         Section         Student Signature  
[BLANK]         [BLANK]         [BLANK]


Attempt all the questions.

---

**CLO # 2:**

**Q1: Your answer should not exceed more than 5 lines.** [10 Marks]

a) Why is over-modularization bad?

b) Why should classes be open for extension but closed for modification? Explain.

c) What are Architectural Patterns and how are they different from Design Patterns?

d) Describe the Layered Architecture style. What are its benefits and limitations?

---

**CLO # 3:**

**Q2: Write a use case description (Enhanced level) to heat food in a microwave oven.** [5 Marks]

---

**CLO # 3:**

**Q3: Consider the following scenario and draw the state transition/machine diagram.** [10 Marks]

During preflight, the system remains locked until all checklist items are verified, fuel quantities exceed minimum requirements, and no system faults are detected — only then does it permit transition to taxi phase. Takeoff initiation demands three concurrent conditions: active ATC clearance, normal engine parameters, and proper flap configuration. The climb phase engages automatically when the aircraft achieves positive rate of climb (≥500 ft/min) with nose-up pitch (>8°) while the landing gear retraction sequence triggers at safe radio altitude (>50 ft). Cruise phase management incorporates altitude band monitoring, where the system automatically calculates top-of-descent (TOD) points based on performance data and requires explicit ATC clearance before initiating descent. Approach phases implement strict stability criteria — the final approach state only transitions to landing when the aircraft maintains glideslope deviation within 0.5°, airspeed within ±5 knots of Vref, and visual runway contact is confirmed. Abnormal transitions like rejected takeoffs or go-arounds activate through priority-interrupt triggers: speed below V1 for aborts or unstable approach parameters (excessive deviation or windshear warnings) triggering automatic TOGA thrust application.

---

Spring 2025
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO #2:**  

**Q4:** Consider the following class diagram.  
[10 Marks]  


![Class diagram showing Items as superclass with Fragrance, Cosmetics, and Clothes as subclasses. GiftHamper is associated with all three via aggregation (diamonds). Items has attributes: + price: double and method: + getPrice(): double. GiftHamper has method: + getTotal(): double.](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class Items {
        + price: double
        + getPrice(): double
    }

    class Cosmetics {
    }

    class Clothes {
    }

    class GiftHamper {
        + getTotal(): double
    }

    Items <|-- Cosmetics
    Items <|-- Clothes
    GiftHamper "1" --o "0..*" Cosmetics
    GiftHamper "1" --o "0..*" Clothes
```

- The diagram shows `Items` as a superclass with `Cosmetics` and `Clothes` as subclasses (inheritance via hollow triangle).
- `GiftHamper` is associated with both `Cosmetics` and `Clothes` via aggregation (hollow diamond), indicating a "has-a" relationship.
- The diagram is incomplete as `Fragrance` is mentioned in the description but not visible in the crop. Only `Cosmetics` and `Clothes` are shown as subclasses of `Items`.

</details>
  

Each gift hamper contains clothes, a fragrance and multiple cosmetics. The total price depends upon the individual items included in a hamper. Draw a sequence diagram showing this process.  

---

**CLO #4:**  

**Q5:** “Welcome Book Point” would like to establish an internet-based online bookstore. [10 Marks]  
The customer can interactively select any book from the categories science, arts and creativity. They can then examine a short description and price of each book, select the ones they want to purchase and proceed to paying for them. To complete payment a form must be filled out with shipping and payment information.  
Payment may be done by credit card (Online) or cash on delivery (COD). The customer may write to a help desk to ask for information. When the order is confirmed, a confirmation email is sent to the customer with details of the order and a token number. The token number can be used to check the status of the order using their internet-based online bookstore. The system must verify the customer’s credentials, request the books from the warehouse, print an invoice and request a delivery to the customer. Implement a function called PrintBookInfo(), This function will display the book price and description. Implement a function called PrintInvoice(), This function will display the order cost and date according to the number of books ordered. You are required to use polymorphic behaviour for implementing PrintBookInfo() function.  

- Draw a class diagram which consists of all the classes in your system their attributes and operations, relationships between the classes, multiplicity specifications, and other model elements that you find appropriate.  
- Then perform implementation in JAVA according to your design.  
**Note:** Marks will be deducted if there is a mismatch between design and implementation.  

---

Spring 2025  
Department of Computer Science

<!-- page 3 -->

Peshawar Campus

---

**CLO # 4:**

**Q6: a)** Consider the following design. Identify which SOLID principle is violated and why? Propose a solution to fix the violation in both design and code aspects.  
[10 Marks]


![UML Class Diagram for Library Manager](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class LibraryManager {
        +addBook(m: Book): void
        +deleteBook(m: Book): void
        +searchBook(s: string): Book*
        +generateReport(): void
    }
```

- The diagram shows a single class named `LibraryManager`.
- The class contains four public methods: `addBook`, `deleteBook`, `searchBook`, and `generateReport`.
- The `searchBook` method returns a pointer to a `Book` object (`Book*`), while the others return `void`.

</details>


b) Consider the following code. Identify which SOLID principle is violated and why? Modify the code to fix the violation.

```text
public class Account {
    protected double balance;
    public void deposit(double amount) {
        if(amount <= 0) {
            throw new IllegalArgumentException("amount < 0");
        }
        balance = balance + amount;
    }
}

public class SavingAccount extends Account {
    @Override
    public void deposit(double amount) {
        super.deposit(amount);
        if(balance < 100) {
            balance = balance - amount;
        }
    }
}
```

---

**CLO # 3:**

**Q7:** TradeSecure, a financial trading company, has built a high-speed trading application [10 Marks] that includes several independent modules such as the OrderManager, RiskManager, and MarketDataFeed. Each module needs to log crucial activities, including trade executions, risk alerts, and market data updates. Initially, each module managed its own logging functionality, which led to conflicts in file writes, inconsistent log formats, and difficulties in debugging because of scattered logs. To address this, the development team decided to implement a mechanism that would ensure only a single shared object manages all the logging activity across the entire application. Now, all modules rely on a shared instance for logging, avoiding duplication and ensuring consistent and centralized logs. This approach helps improve performance by avoiding conflicting resources and makes the system easier to maintain and debug. However, it's not immediately obvious how the shared logging object is managed to ensure there's only one of it in the whole system.

a) Which design pattern is the most appropriate for the above scenario.

b) Clearly draw the design implementation of the design pattern selected for the above scenario.

--- Good Luck 🤝 ---

Spring 2025  
Department of Computer Science
