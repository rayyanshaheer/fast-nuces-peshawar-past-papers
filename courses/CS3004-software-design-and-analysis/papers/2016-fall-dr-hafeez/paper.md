# 2016-fall-dr-hafeez

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** _________________________ (e.g. CS14ABC)  
**Semester:** FALL – 2016  
**Time Allowed:** 1:00 hour  
**Course:** Object Oriented Analysis & Design (OOAD)  

**Examination:** Sessional - II  
**Total Marks:** 50  
**Weightage:** 15  
**Date:** 29-10-2016  
**Instructor:** Dr. Hafeez  

---

**NOTE:** Attempt all questions.

---

## Question # 01: Give short answers of the following questions? [Marks: 05x3]

1. What are the motivations of doing software analysis? List all the artifacts that we discussed for software analysis with one line description of each?

2. Explain with example what is Cohesion property of a software module? Which one will you prefer, high or low cohesion? Give one example.

3. What is Coupling property of software modules/layers? Why is tight coupling from lower to higher layers avoided?

---

## Question # 02:

What are operation contracts? Why do we write them? Write pre and post conditions of all the operations in the following system sequence diagram of a Process Sale use case? [Marks: 15]


![System Sequence Diagram for Process Sale Scenario](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
sequenceDiagram
    participant Cashier as Cashier
    participant System as :System

    Note over Cashier: external actor to system

    Cashier->>System: makeNewSale
    loop (more items)
        Cashier->>System: enterItem(itemID, quantity)
        System-->>Cashier: description, total
    end
    Cashier->>System: endSale
    System-->>Cashier: totalAmount
    Cashier->>System: performPayment
    System-->>Cashier: thankYou
```

- The diagram shows a sequence of interactions between a Cashier (external actor) and the System during a sale process.
- A loop is used to handle multiple items, with the condition "(more items)".
- All messages are labeled with their purpose, and responses from the System are shown with dashed lines.
- The diagram is titled "Process Sale Scenario".

</details>


---

## Question # 03:

Consider the following conceptual classes of the Point of Sale (POS) case study. Create a domain model of these classes which includes associations, attributes, as well as cardinality among associations. [Marks: 20]


![Conceptual Classes Diagram for POS Case Study](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    Register --> Item
    Register --> Store
    Register --> Sale
    Sale --> SalesLineItem
    SalesLineItem --> Item
    SalesLineItem --> Customer
    Customer --> Store
    Customer --> Ledger
    Ledger --> CashPayment
    CashPayment --> Sale
    Item --> ProductCatalog
    ProductCatalog --> ProductDescription
```

- The diagram represents a conceptual class model for a Point-of-Sale (POS) system.
- Relationships are shown as directed edges from source to target classes.
- Some classes (e.g., Customer, Store) appear to have multiple incoming relationships, indicating associations from multiple entities.
- The diagram does not include explicit cardinalities or attributes, only class associations.

</details>


---

Object Oriented Analysis & Design (OOAD)
