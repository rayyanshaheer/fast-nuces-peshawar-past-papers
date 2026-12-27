# 2021-spring-final

# National University
of Computer & Emerging Sciences Peshawar Campus

**Program:** BS-CS-6 & 8  
**Semester:** Spring-2021  
**Time Allowed:** 3 hours  
**Course:** Software Engineering  

**Examination:** Final Term  
**Total Marks:** 40  **Weightage:** 40%  
**Date:** 5 July 2021  
**Instructor Name:** Usama Musharaf  

---

**NOTE:** Attempt all questions.

---

**Q1:** Suppose we were building the payment module for our e-commerce website. Customers order products on the site and pay using different payment options like a credit card or a debit card. When a customer provides their card details, we want to validate it, run it through a third-party fraud detection system, and then send the details to a payment gateway for processing. While some basic validations are required on all cards, there are additional validations needed on credit/debit cards. The system is designed using the Open-Close Principle and hence it is open for extension and closes for modification.


![UML class diagram showing Payment as base class with attributes: -name, -card_no, -verification_code, -expiry_date and methods: +validate(), +fraud_checks(), +send_to_payment_gateway(). Subclasses: CreditCard, DebitCard, RewardCard, Bitcoins. Each subclass has methods: +operation1(), +operation2(), +operation3(). RewardCard inherits from Payment. CreditCard, DebitCard, and Bitcoins also inherit from Payment. Inheritance arrows point from subclasses to Payment. The diagram includes a triangle symbol indicating inheritance from Payment to RewardCard.](assets/fig_p01_01.png)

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
        +fraud_checks()
        +send_to_payment_gateway()
    }

    class CreditCard {
        +operation1()
        +operation2()
        +operation3()
    }

    class DebitCard {
        +operation1()
        +operation2()
        +operation3()
    }

    class RewardCard {
        +operation1()
        +operation2()
        +operation3()
    }

    class Bitcoins {
        +operation1()
        +operation2()
        +operation3()
    }

    Payment <|-- CreditCard
    Payment <|-- DebitCard
    Payment <|-- RewardCard
    Payment <|-- Bitcoins
```

- Inheritance relationships are shown with solid lines and hollow triangle arrows pointing from subclasses to the `Payment` superclass.
- All subclasses (`CreditCard`, `DebitCard`, `RewardCard`, `Bitcoins`) contain identical methods: `operation1()`, `operation2()`, `operation3()`.
- The `Payment` class has four private attributes and three public methods.

</details>


All is well and our system is processing payments as expected. For example, what if the business decides to accept Bitcoins or at some point, the marketing team decides to introduce reward points to increase customer loyalty. Customers get a small number of reward points for each purchase. They can use the points to buy products on the site.

- Ideally, we should be able to just add a RewardsCard class that extends the Payment class and be done with it. But we find that adding it violates the Liskov Substitution Principle! There are no fraud checks for Reward Cards and no need to send details to payment gateways. How can we fix the design that should be ideal for maintainability? Refactor the design and also write some justification about your strategy. While refactoring the design, avoid multi-level inheritance as it can lead our design towards complexity. [6]
