# 2022-spring-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---


**Program:**  
**Semester:** Spring-2022  
**Time Allowed:** 03 hour  
**Course:** CS4071-Enterprise Systems Development  

**Examination:** Final  
**Total Marks:** 80 **Weightage:** 40  
**Date:**  
**Instructor Name:**  

---

**NOTE:** Attempt all questions.

---

## Q1. 
An Entity Relationship Diagram (ERD) is given below that depicts relationships among the entities within a Campus Management System. Considering the entity-relation diagram, create the Odoo models (models.Model). Make sure to create all the relational fields as per ERD diagram. Entry examples are given with each field. For example, the “name” and “years” fields of “ProgramType” is entered by the user. The “title” field of the “Program” table is entered by the user. The “name” for the “Program” table is computed by concatenating its “title” with the name of “ProgramType”. The “name” for the “ProgramOffer” is computed by concatenating “title” from “Program”, “name” from ProgramType, and “name” from “Session” table.  
**[15 Marks]**

[[FIGURE: 260,495,800,695 | Entity Relationship Diagram (ERD) for Campus Management System showing entities: Program (cms.program), ProgramType (cms.programtype), ProgramOffer (cms.programoffer), Session (cms.session) with their fields and relationships. Fields include: Program - name (Char, Computed), title (Char, Mandatory), years (Integer, related); ProgramType - name (Char, Mandatory), years (Integer, Mandatory); ProgramOffer - name (Char, Computed), state (Char, Selection field, Non-Editable [Draft/Approved]); Session - name (Char, Mandatory). Relationships: Program to ProgramType (1-to-1), Program to ProgramOffer (1-to-many), ProgramType to Session (1-to-many), ProgramOffer to Session (many-to-1). Examples: BSCS - Bachelor, 16; BSCS (2018-22) - Bachelor, Draft; Bachelor, 16; 2018-22.]]

---

## Q2. 
Odoo provides two main data-driven mechanisms to manage or restrict access to data namely, Access Control List, and Record Rules. Explain these mechanisms with the help of examples.  
**[10 Marks]**

---

## Q3. 
Discuss the MVC and how it works in the Odoo.  
**[10 Marks]**
