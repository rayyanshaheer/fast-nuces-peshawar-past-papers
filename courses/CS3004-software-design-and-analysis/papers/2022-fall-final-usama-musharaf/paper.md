# 2022-fall

# National University  
of Computer & Emerging Sciences Peshawar Campus  

---

**Program:** BS(CS)-5  
**Semester:** Fall-2022  
**Time Allowed:** 3 hours  
**Course:** Software Design & Analysis (CS3004)  
**Examination:** Final  
**Total Marks:** 100 Weightage: 50%  
**Date:** 24 Dec 2022  
**Instructor Name:** Usama Musharaf  

---

**NOTE:** Attempt all questions.

---

## Question # 1: CLO-2  
**Marks: [5]** **Time: [10 mins]**

**Library Management System:** A Library lends books and magazines to member, who is registered in the system. It also maintains the purchase of new books and magazines for the Library. A member can reserve a book or magazine that is not currently available in the library so that when it is returned or purchased by the library, that person is notified. The library admin can easily create, replace and delete information about the books, members, and reservations in the system. The book transactions are stored in the database. The fine list while the member returns the book after the due date must be generated.

a. Draw a use case diagram by showing actors and their interactions with the system.

---

## Question # 2: CLO-2  
**Marks: [10]** **Time: [20 mins]**

**Fire Alarming System:** The owner of a large multi-stored building wants to have a computerized fire alarm system for his building. Smoke detectors and fire alarms would be placed in each room of the building. The fire alarm system would monitor the status of these smoke detectors. Whenever a fire condition is reported by any of the smoke detectors, the fire alarm system should determine the location at which the fire condition is reported by any of the smoke detectors, and then sound the alarms only in the neighboring locations. The fire alarm system should also flash an alarm message on the computer console.

- Object Oriented Analysis is concerned with creating a domain model from the perspective of objects. For your reference, an object domain model of the banking system is given below in Figure 1.

**Your task is to**

a. Identify objects for the fire alarm system and find a possible association between objects (no need to show attributes and methods).


![Object Domain Model for Banking System](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    Bank -->|1| ATMSystem
    Bank -->|1| Customer
    Bank -->|1| Account
    Customer -->|1..2| Account
    Account -->|1| Transaction
    Customer -->|1| Bank
    Account -->|1| Bank
    ATMSystem -->|1| Bank
    Customer -->|has| Account
    Account -->|has| Transaction
    Bank -->|manages| Account
    Bank -->|serves| Customer
    Customer -->|<<abstract>>| Retail Customer
    Customer -->|<<abstract>>| Business Customer
    Account -->|<<abstract>>| Savings
    Account -->|<<abstract>>| Cheque
    Account -->|<<abstract>>| Cash Management
```

- The diagram represents an object domain model for a banking system with classes and their relationships.
- `<<abstract>>` denotes abstract classes (Customer and Account) that are specialized into concrete subclasses.
- Cardinalities (e.g., 1, 1..2) are preserved on relationships.
- Relationships are labeled with roles (e.g., "has", "manages", "serves").

</details>


**Figure 1 Object Domain Model**

---

Software Design & Analysis (CS3004)  
1

<!-- page 2 -->

**Question #3: CLO-3**  
**Marks: [10]** **Time: [20 mins]**

---

**Vending Machine:** A vending machine sells ready-to-eat items (chocolate bars, cookies, candies, etc.). Each item has a price and a name. A customer can buy an item by inserting cash into the machine. The following functional requirements are listed below for the given scenario:

- The vending machine displays a welcome message with all products and prices.
- A person should be able to insert cash into the machine & choose an item.
- The Machine should confirm the inserted cash with the price of the selected item.
- The machine must display an error in case of insufficient cash or an unavailable item.
- Finally, if all the above steps succeed then the user gets the selected item.

**Your task is**

1. To identify states and draw a class diagram using a state design pattern. Also, reflect implementation details by showing attributes and methods.

---

**Question #4: CLO-4**  
**Marks: [20]** **Time: [40 mins]**

---

Suppose we were building the payment module for our e-commerce website. Customers order products on the site and pay using different payment options like a credit card or a debit card. When a customer provides their card details, we want to validate it, run it through a third-party fraud detection system, and then send the details to a payment gateway for processing. The system is designed using the Open-Close Principle and hence it is open for extension and closes for modification as shown in Figure 2.


![Class Diagram showing abstract class Payment with attributes: -name, -card_no, -verification_code, -expiry_date, and abstract methods: +validate(), +fraud_check(), +send_to_payment_gateway(); two subclasses Credit Card and Debit Card inheriting from Payment, each implementing the abstract methods](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class Payment {
        -name
        -card_no
        -verification_code
        -expiry_date
        +validate()
        +fraud_check()
        +send_to_payment_gateway()
    }

    class "Credit Card" {
        +validate()
        +fraud_check()
        +send_to_payment_gateway()
    }

    class "Debit Card" {
        +validate()
        +fraud_check()
        +send_to_payment_gateway()
    }

    Payment <|-- "Credit Card"
    Payment <|-- "Debit Card"
```

- The `Payment` class is marked as abstract with abstract methods `validate()`, `fraud_check()`, and `send_to_payment_gateway()`.
- Both `Credit Card` and `Debit Card` inherit from `Payment` and implement the abstract methods.
- The diagram uses standard UML notation for inheritance (hollow triangle) and class attributes/methods.

</details>


**Figure 2 Class Diagram**

All is well and our system is processing payments as expected. For example, what if the business decides to accept Bitcoins or at some point, the marketing team decides to introduce reward points to increase customer loyalty. Customers get a small number of reward points for each purchase. They can use the points to buy products on the site. Ideally, we should be able to just add a RewardsCard and Bitcoin classes that extends the Payment class and be done with it as shown in Figure 3. But we find that adding it violates the Liskov Substitution Principle!. There are no fraud checks for Reward Cards and no need to send details to payment gateways.

---

Software Design & Analysis (CS3004)  
2

<!-- page 3 -->


![Class Diagram showing abstract class Payments with attributes -name, -card_no, -verification_code, -expiry_date and abstract methods +validate(), +fraud_checks(), +send_to_payment_gateway(). Subclasses CreditCard, RewardCard, Bitcoins, DebitCard inherit from Payments. Handwritten notes indicate "Non Existing Pay", "Rewarded", "Bitcoin", and "Adding these two classes violates Liskov Substitution Principle".](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    abstract class Payments {
        -name
        -card_no
        -verification_code
        -expiry_date
        +validate()
        +fraud_checks()
        +send_to_payment_gateway()
    }
    class CreditCard {
        +process_payment()
    }
    class RewardCard {
        +apply_rewards()
    }
    class Bitcoins {
        +mine_bitcoins()
    }
    class DebitCard {
        +check_balance()
    }
    Payments <|-- CreditCard
    Payments <|-- RewardCard
    Payments <|-- Bitcoins
    Payments <|-- DebitCard
```

- The diagram shows an abstract class `Payments` with four private attributes and three public abstract methods.
- Four concrete subclasses (`CreditCard`, `RewardCard`, `Bitcoins`, `DebitCard`) inherit from `Payments`, indicated by the hollow triangle arrows.
- The diagram is a UML class diagram with standard notation for abstract classes and inheritance.

</details>


- How can we fix the design that should be ideal for maintainability? Re-Structure the design and also write some justification about your strategy. While refactoring the design, avoid multi-level inheritance as it can lead our design towards complexity.

**Question #5: CLO-4**  
**Marks: [20]** **Time: [40 mins]**

Software Refactoring is the process of restructuring existing design/code without changing its external behavior. As a software designer, you might come across a situation where you need to improve the quality of an existing design. Consider the following design, in which a user creates a post, and then the post content gets saved into MySql. A class diagram (see Figure 4) and code snippet are given for your reference.


![Class Diagram showing CreatePost class with attributes -id : int, -title : string, -content : string and methods +create(), +display(), +saveToMysql(). CreatePost has a composition relationship with MySql class which has a method +save(). Client class has a method +main() : void and inherits from CreatePost. Labeled as Figure 4 Class Diagram.](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class CreatePost {
        -id : int
        -title : string
        -content : string
        +create()
        +display()
        +saveToMysql()
    }

    class MySql {
        +save()
    }

    class Client {
        +main() : void
    }

    CreatePost "1" --* "1" MySql : composition
    Client --|> CreatePost : inheritance
```

- Composition relationship: `CreatePost` contains `MySql` (filled diamond at `CreatePost` end).
- Inheritance: `Client` inherits from `CreatePost` (empty triangle pointing to `CreatePost`).
- All class names and members are preserved as shown in the diagram.

</details>


Software Design & Analysis (CS3004)

<!-- page 4 -->

# Code Snippet

```java
public class CreatePost {
    private int id;
    private String title;
    private String content;
    MySql post;

    public void create(int id, String title, String content) {
        this.id = id;
        this.title = title;
        this.content = content;
    }

    public void saveToMysql() {
        MySql post = new MySql();
        post.save(content);
    }

    public void display() {
        System.out.println("ID " + id);
        System.out.println("Title " + title);
        System.out.println("Content " + content);
    }
    // end of CreatePost class
}
```

```java
public class MySql {
    String mysqlPost;

    public void save(String post) {
        mysqlPost = post;
        System.out.println("Post Content saves in MySql database");
    }
} // end of MySql class
```

```java
public class Client {
    public static void main(String[] args) {
        CreatePost createpost = new CreatePost();
        createpost.create(1, "Inflation", "Inflation in Pakistan....");
        createpost.saveToMysql();
        createpost.display();
    }
} // end of client class
```

In the given code snippet, it can be observed that there are some dependencies. A High-level module/class (CreatePost) is depending on the low-level module/class (MySql) or in other words, abstractions are depending on details which is a violation of the **dependency inversion principle**. The process of storing post content in the MySql database is tightly coupled with some particular implementations (save() function of MySql class). In the future, if we want to save a post in MongoDB or some other database, we will have to modify our existing code (CreatePost class) which is also a violation of the **open-close principle**. Once we start messing with code that is already written and tested, there are more chances to introduce bugs.

**Your task is**

a. To refactor the design and code to convert strong coupling to weak coupling by using the Dependency Inversion Principle.

---

**Question # 6: CLO-5**  
**Marks: [20] Time: [30 mins]**

## ATM System:

A local bank intends to install a new automated teller machine (ATM) to allow users (i.e., bank customers) to perform basic financial transactions. ATM users should be able to view their account balance, withdraw cash (i.e., take money out of an account) and deposit funds (i.e., place money into an account). Consider the class diagram in Figure 5 for your reference:

Software Design & Analysis (CS3004)  
4

<!-- page 5 -->


![Class Diagram showing Transaction as base class with BalanceInquiry, Withdrawal, and Deposit as subclasses](assets/fig_p05_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class Transaction {
        - accountNumber : Integer
        + getAccountNumber()
        + execute()
    }

    class BalanceInquiry {
        + execute()
    }

    class Withdrawal {
        - amount : Double
        + execute()
    }

    class Deposit {
        - amount : Double
        + execute()
    }

    Transaction <|-- BalanceInquiry
    Transaction <|-- Withdrawal
    Transaction <|-- Deposit
```

- The diagram shows a class hierarchy with `Transaction` as the superclass.
- `BalanceInquiry`, `Withdrawal`, and `Deposit` are subclasses inheriting from `Transaction`.
- All subclasses override or implement the `execute()` method.
- The `Transaction` class has a private attribute `accountNumber` and public methods `getAccountNumber()` and `execute()`.

</details>


Figure 5 Class Diagram

Your task is to write a complete java code according to the design constraints mentioned below.

- Each class should have a single responsibility.
- Behaviour of the system should be open for extension but closed for modifications as shown in Figure 5
- Use Factory Design Pattern for the delegation of object creation to achieve loose coupling.
Note: You may make your own intuition about methods/functions.

Question # 7: CLO-5 Marks: [15] Time: [20 mins]

Singleton Design Pattern ensures that there is only one instance of a class and provides a global point of access to it. Consider the scenario of an ATM transaction given in Question # 6 and write a java code to restrict the creation of multiple instances of transaction class.

GOOD LUCK!

Software Design & Analysis (CS3004)
