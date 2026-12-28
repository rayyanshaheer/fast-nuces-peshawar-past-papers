# 2022-final

Q4. Considering the views below, answer the following questions.  
[7 + 8 = 15 Marks]

i. Create an ERD diagram from the views. Make sure to include all the tables and the relationships between them. If a form view is missing for a table, then consider the table has only one field i.e. "name".

ii. Write Odoo class (Python) for Department, and Student tables.


![Department Form showing Department Name, Students (Student Name with "add a line" circled as 1), Employees (Teacher Name with "add a line" circled as 2)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Department Name: Computer Science] --> B[Students]
    B --> C[Student Name]
    C --> D[Add a line]
    D --> E[1]
    A --> F[Employees]
    F --> G[Teacher Name]
    G --> H[Add a line]
    H --> I[2]
```

- The diagram represents a "Department Form" with two main sections: Students and Employees.
- "Add a line" is circled and labeled with numbers 1 (under Students) and 2 (under Employees), indicating interactive or editable fields.
- The structure is hierarchical, with Department Name at the top, branching into Students and Employees, each containing a name field followed by an "Add a line" placeholder.

</details>


![View after clicking "add a line" on Department Form encircled and marked as 1: Add: Students with Student Name list (S1, S1, S1, S4, S5, S5) and search/filter options](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Add: Students] --> B[Search]
    B --> C[Filters]
    B --> D[Group By]
    B --> E[Favorites]
    B --> F[1 5 / 5]
    B --> G[< >]
    A --> H[Student Name]
    H --> I[S1]
    H --> J[S1]
    H --> K[S1]
    H --> L[S4]
    H --> M[S5]
    H --> N[S5]
    A --> O[Select All]
    A --> P[Add]
    A --> Q[Cancel]
```

- The diagram represents a UI dialog box titled "Add: Students" with a search bar and options for filters, group by, favorites, and pagination (1 5 / 5).
- Below the search bar is a list of student names: S1 (three times), S4, S5 (twice), each with a checkbox.
- At the bottom are three buttons: "Select All", "Add", and "Cancel".
- The checkboxes next to student names are visually present but not individually labeled in the diagram.

</details>




Q5. Discuss the three types of inheritance in Odoo, and give one example code for each type. [10 Marks]

Q6. Briefly answer the following question, all questions carry equal marks.  
[20 Marks]

iii. Explain the purpose of the form, tree, search, and kanban views used in Odoo.

iv. Discuss the importance of workflow in Odoo

v. Relations between Odoo models are represented by relational fields. Discuss the three types of relational fields in Odoo.

vi. The ORM adds five fields by default in every Odoo model. Mention the name of those five fields, and also explain the purpose of those fields.

2
