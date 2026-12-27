# 2022-spring-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

Program:  
Semester: Spring-2022  
Time Allowed: 01 hour  
Course: CS4071-Enterprise Systems Development  

Examination: Sessional-II  
Total Marks: 30 Weightage: 10  
Date:  
Instructor Name:  

---

**NOTE:** Attempt all questions.

---

## 1) An Entity Relationship Diagram (ERD) is given below that depicts relationships among the entities within a Sale Management System. Considering the entity-relation diagram, answer the questions given below.  
**(6 + 5 + 3 = 14 Marks)**


![Entity Relationship Diagram (ERD) showing Customer, User, SaleOrder, Product, and SaleOrderLine entities with relationships and attributes](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
erDiagram
    Customer ||--o{ SaleOrder: customer_id
    User ||--o{ SaleOrder: validated_by
    User ||--o{ SaleOrder: confirmed_by
    Product ||--o{ SaleOrderLine: product_id
    SaleOrder ||--o{ SaleOrderLine: sale_order_id

    Customer {
        name
    }

    User {
        name Char
    }

    SaleOrder {
        sale_date Date
        customer_id Relationship
        state Selection [draft, validated, confirmed]
        validation_date Date
        validated_by Relationship res.user
        confirmation_date Date
        confirmed_by Relation res.user
        total_amount Float
        product_ids Relationship
        sale_order_lines Relationship
    }

    Product {
        name
    }

    SaleOrderLine {
        sale_order_id Relationship
        product_id Relationship
        quantity Integer
        unit_price Float
        sub_total Float
    }

    %% Legend annotations (not part of ERD, but for reference)
    %% One2Many: ||--o{ (min=0) or ||--|{ (min=1)
    %% Many2Many: o{--o{ (min=0) or |{--o{ (min=1)
```

- Relationships are shown with cardinality: `||` indicates mandatory one, `o{` indicates optional many.
- `SaleOrder` has optional relationships to `User` for validation and confirmation.
- `SaleOrderLine` links `SaleOrder` and `Product` in a many-to-many relationship via two one-to-many links.
- All relationships are directed from parent to child, as per standard ERD notation.

</details>


### 1) Create Odoo models for the given ERD using python code.

### 2) Write down python methods to implement a workflow for the sale process. To implement the workflow, the state column will be used. The state column has three states (draft, validated, confirmed). The workflow starts in a draft state, the user then validates the record by clicking on the “Validate” button. Finally, the validated record is confirmed by another user by clicking on the “Confirm” button. Moreover, make sure the columns (state, validation_date, validated_by, confirmation_date, and confirmed_by) are updated accordingly.  
[Note: Python code to get a current user inside a method => “user_id = self.env.uid”]

### 3) Discuss the importance of workflows in Odoo.
