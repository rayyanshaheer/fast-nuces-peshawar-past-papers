# final

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO #2: Implement software design patterns as a part of software construction activity**

**Q3: Question statement ............**  
[10 marks]  

The function below processes an online shopping cart: it calculates the total price, applies tier-based discount based on the customer type, adds sales tax, formats an invoice string, and updates the inventory state.

**Refactoring Instructions**  
1. **Extract Functions**: Separate the distinct responsibilities (discount calculation, total calculation, invoice formatting, and inventory updating) into dedicated functions.  
2. **Eliminate Magic Numbers & Repeated Switches**: Replace the if/elif chain for customer discounts with a cleaner structure (e.g., dictionary mapping or dedicated strategy functions) that aligns with the benefits of refactoring studied in class.

```python
# cart_processor.py
def process_shopping_cart(cart, customer_type, tax_rate=0.08):
    # Calculate initial subtotal
    subtotal = 0
    for item in cart['items']:
        subtotal += item['price'] * item['quantity']
    
    # Apply discount based on magic codes/strings
    discount = 0
    if customer_type == "REGULAR":
        if subtotal > 100:
            discount = subtotal * 0.05
    elif customer_type == "VIP":
        if subtotal > 200:
            discount = subtotal * 0.15
        else:
            discount = subtotal * 0.10
    elif customer_type == "EMPLOYEE":
        discount = subtotal * 0.25

    discounted_subtotal = subtotal - discount
    # Calculate tax and final total (8% tax rate default)
    tax_amount = discounted_subtotal * tax_rate
    final_total = discounted_subtotal + tax_amount
    # Format invoice text directly inside the processing logic
    invoice = f"--- INVOICE FOR {cart['customer_name']} ---\n"
    for item in cart['items']:
        invoice += f"- {item['name']} x{item['quantity']}: ${item['price'] * item['quantity']:.2f}\n"
    invoice += f"Subtotal: ${subtotal:.2f}\n"
    invoice += f"Discount: -${discount:.2f}\n"
    invoice += f"Tax: ${tax_amount:.2f}\n"
    invoice += f"Total Due: ${final_total:.2f}\n"
    # Update inventory
    for item in cart['items']:
        item['stock_count'] -= item['quantity']
    return final_total, invoice
```

---

Spring 2024  
Department of Computer Science

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS)  
**Semester:** Fall-2017  
**Time Allowed:** 3 hour  
**Course:** Object Oriented Analysis and Design  

**Examination:** Final  
**Total Marks:** 94  
**Weightage:** 50  
**Date:** 20<sup>th</sup> Dec 2017  
**Instructor Name:** M. Taimoor Khan  

---

**NOTE:** Attempt all questions.

---

## Question 1: Explain the following in no more than three sentences: [25 Marks]

- Agile manifesto  
- Design phase artifacts  
- Specification perspective of UML  
- What information is captured by operation contracts  
- Differentiate between strict and relaxed layered architecture  

---

## Question 2: Briefly describe the two main reasons that the waterfall model did not provide a way of structuring software projects so that they would be controllable. [6 Marks]

---

## Question 3: What type of activities are focused in the elaboration phase of the Unified Process. [6 Marks]

---

## Question 4: Differentiate between iterative, incremental and evolutionary process models. [6 Marks]

---

## Question 5: In the context of GRASP design patterns, what would be the impact of creator patterns on cohesion and coupling. [6 Marks]

---

## Question 6: Draw activity diagram and usecase diagram for the given scenario. [10 + 10 Marks]

> 1. The worker tells the system the identity of a member who wishes to check out books.  
> 2. The system confirms that the member is allowed to check out books, and remembers the member's identity.  
> 3. The worker tells the system the identity of a book this member is checking out.  
> 4. The system confirms that the book is available, calculates the due date based on whether the member is a faculty or a student, and records that the member has checked out this book, which is due on the calculated due date, and makes that information available from the library catalog.  
> 5. The system tells the worker the due date (which also confirms that the book has been checked out).  
> 6. The worker repeats steps 3-5 for checking out multiple books.

---

## Question 7: Name the possible classes. Draw sequence diagram and class diagram for it. [5 + 10 + 10 Marks]

> Promotion is being offered on items that are relatively steady in sale. The items on promotion have their prices cut down by a given percentage when purchased in bulk. The system should check whether the items purchased are on promotion and are more than the quantity required for promotion. The amount is deducted by the given percentage to lower the price. Other items are sold normally.

---

*[Figure: END stamp]*

*[Figure: small box with "P-1" and "P-2" inside]*

<!-- page 3 -->

**National University**  
of Computer & Emerging Sciences Peshawar Campus  

---

**Program:** BS(CS)  
**Semester:** Fall-2019  
**Time Allowed:** 03 hours  
**Course:** Object Oriented Analysis and Design  
**Examination:** Final  
**Total Marks:** 100 Weightage: 45  
**Date:** 19/12/2019  
**Instructor Name:** Taimoor Khan  

---

**NOTE:** Attempt all questions.

---

**Question 1:** Draw domain model and class diagram for the following scenario. [10 + 10 Marks]

A hockey league is made up of at least four hockey teams. Each hockey team is composed of six to twelve players. One player captains the team. A team has a number and a record. Players have a number and a position. Hockey teams play games against each other. Each game has a score and location. Teams are sometimes lead by a coach. A coach has a level of accreditation and a number of years of experience. One coach can coach multiple teams. Coaches and players have names and addresses.

---

**Question 2:** Draw system sequence diagram for the following scenario. Write operation contracts and draw operation contract diagram for the system event ‘selecting ingredients’. [10 + 5 + 10 Marks]

This cooking App will advise the recipe of cooking food, but not tell you the ingredients. In fact, it will first ask the users about the available ingredients and will come up with a dish that can be made with those ingredients on its own, so that the user won’t have to rush for other additives.

---

**Question 3:** Draw use case diagram having all requirements and the associated actors. [10 Marks]

Find a tutor in your locality App helps to find tutors in a given city. Within a city the tutors can be searched for specific skills and experience. A list of relevant tutors is returned. Students can visit tutor profiles and read their reviews. A student can request for the services of a tutor mentioning location and timing. The tutor may accept, reject or respond with a query. Students are allowed to review tutors after completing the course from them.

---

**Question 4:** Draw sequence diagram for the following scenario. Draw partitioned activity diagram as well [10 + 10 Marks]

Promotion is being offered on items that are relatively steady in sale. The items on promotion have their prices cut down by a given percentage when purchased in bulk. The system should check whether the items purchased are on promotion and is more than the quantity required for promotion, the amount is deducted by the given percentage to lower the price. Other items are sold normally.

**Note:** Possible classes can be Item, Sale, Promotion.

---

**Question 5:** Briefly answer the following. [5 + 5 + 5 + 5 Marks]

a) Considering GRASP patterns, what is the impact of information expert on cohesion and coupling.

b) What classes can create objects of other classes following the creator pattern.

c) Differentiate between the types of requirements.

d) Differentiate between strict and relaxed layered logical architecture of a software.

e) What are the advantages of agile process models.
