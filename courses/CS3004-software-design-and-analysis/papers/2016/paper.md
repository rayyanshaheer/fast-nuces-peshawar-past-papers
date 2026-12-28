# 2016

National University  
of Computer & Emerging Sciences (Peshawar Campus)

Program: FALL – 2016  
Time Allowed: 1.00 Hour  
Total Marks: 50, Weightage: 15  
Date: 29-10-2016  
Course: Object Oriented Analysis & Design (OQAD)  
Instructor: Dr. Hafeez  

---

**NOTE:** Attempt all questions.

---

**Question # 01:** Give short answers of the following questions? [Marks: 05x3]

1. What are the motivations of doing software analysis? List all the artifacts that we discussed for software analysis with one line description of each?

2. Explain with example what is Collection property of a software module? Which one will you prefer high or low cohesion? Give one example.

3. What is Coupling property of software modules/layers? Why tight coupling from lower to higher layers is avoided?

---

**Question # 02:**

What are operation contracts, why we write them? Write pre and post conditions of all the operations in the following system sequence diagram of Process Sale use case? [Marks: 15]


![System Sequence Diagram showing Customer, System, and multiple message flows including "Process Sale", "Validate Item", "Update Inventory", etc.](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
sequenceDiagram
    participant Customer
    participant System

    Customer->>System: Process Sale
    System->>System: Validate Item
    System->>System: Check Inventory
    System->>System: Update Inventory
    System->>System: Generate Receipt
    System->>Customer: Display Receipt
```

- The diagram shows a sequence of interactions between a Customer and a System.
- Messages are ordered chronologically from top to bottom.
- The System performs internal steps (Validate Item, Check Inventory, Update Inventory, Generate Receipt) after receiving the initial "Process Sale" message.
- The final message "Display Receipt" is sent back to the Customer.

</details>


---

**Question # 03:**

Consider the following conceptual classes of the Point of Sale (POS) case study. Create domain model of these classes which includes associations, attributes, as well as cardinality among associations. [Marks: 20]


![Diagram showing classes: Register, Item, Store, Sale, Ledger, Customer, Cashier, Sales LineItem, Product Description, Product Catalog, Cash Payment](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Register] --> B[Item]
    B --> C[Store]
    C --> D[Sale]
    D --> E[Ledger]
    D --> F[Customer]
    D --> G[Cashier]
    D --> H[Sales LineItem]
    H --> I[Product Description]
    I --> J[Product Catalog]
    H --> K[Cash Payment]
```

- The diagram represents a class hierarchy or association structure in an object-oriented model for a retail system.
- Arrows indicate relationships or dependencies between classes (e.g., a Sale involves a Customer, Cashier, and Sales LineItem).
- Some relationships are multi-directional or implied by context (e.g., Sales LineItem connects to Product Description and Product Catalog).

</details>


Object Oriented Analysis & Design (OQAD)
