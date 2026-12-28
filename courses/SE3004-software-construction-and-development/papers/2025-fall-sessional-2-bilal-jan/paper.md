# 2025-fall

National University of Computer & Emerging Sciences  
Peshawar Campus  

Software Construction and Development  
(SE3001, SE3005)  

Date: November 07, 2025  
Course Instructors: Dr. Bilal Jan  
Sessional-2 Exam  
Total Time (Hrs): 02  
Total Marks: 60  


| CLO # | Outcome | CLO # | Outcome |
|-------|---------|-------|---------|
| CLO-1 | Understand the role of design and its major activities within the OO software development process, with focus on the Unified process. | CLO-2 | Develop OO design models and refine them to reflect implementation details. |
| CLO-3 | Evaluate different architectures for a medium size software. | CLO-4 | Implement design model using an OO programming languages. |

---

**Q1. (Marks 15, CLO-3)** Explain Unit Testing. You are given the following sample Python code that calculates final price of an item after a discount is applied:

```python
def calculate_discounted_price(price, discount_percent):
    """Calculates the final price after applying a discount."""
    if price < 0 or not (0 <= discount_percent <= 100):
        raise ValueError("Invalid price or discount percentage.")
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount
```

Write a suite of unit tests for this function using Python unittest module that checks for:

i. The function calculates a discount correctly for a standard, valid case.  
ii. The function handles an edge case correctly, such as a 0% or 100% discount  
iii. The function correctly raises a ValueError when provided with invalid input, such as a negative price.

---

**Q2 (Marks 15, CLO-1 and CLO-3):**  
A development team is building a new "Library Management System". In their initial version, the code that handles the user interface (e.g., the UI for a librarian to process a returned book), the business logic (e.g., checking the book's status, verifying the student's membership, checking for overdue status, and calculating fines), and the database access (e.g., updating the book's availability and saving the fine information) are all mixed together in the same code files.

**Part A:** Identify and explain the core software design principle that this initial design violates.

**Part B:** Propose a more robust architectural pattern for this system using the principles of Clean Architecture. Describe the different layers you would create and explain the specific responsibility of each layer in the context of the book return process.

**Part C:** How does your proposed architecture improve the system's maintainability, reusability, and testability?

<!-- page 2 -->

Q.3 (Marks 15, CLO-1&2) In the following, a sample code snippet is shown for the return of a book in a typical Library Management System. The code is not clean in a variety of cases. Apply the concepts of Clean Functions and convert the following in the best possible way, so that the code is easily understood, managed, and scaled. You can use a mix of different command or query functions to address the core implementation for a successful book return.

```python
# input to the functions are, book object, student object, and current date
def process_return(book, member, now):
    # Does too much in one place
    if book is None or member is None or book.get('status') != 'borrowed':
        return {'ok': False, 'msg': 'invalid'}
    # overdue calc inline
    if now > book['due_date']:
        days = (now - book['due_date']).days
        member['total_fines'] = member.get('total_fines', 0) + days * 2.0
        if 'fine_history' not in member:
            member['fine_history'] = []
        member['fine_history'].append({'amount': days * 2.0, 'date': now})
    book['status'] = 'available'
    book['borrowed_by'] = None
    book['due_date'] = None
    return {'ok': True}
```

Q4: (Marks 15, CLO-1, CLO-2):  
Imagine you are designing the software for a Car Rental Company's vehicle management system. You have a Car class that is responsible for assembling a car. The Car class depends on several key components: an Engine, Wheels, and a Steering system.  

In the initial design, the Car class's constructor directly creates the specific instances of the components it needs. For example, to create a sports car, the constructor might look like this:

```python
class SportsCar:
    def __init__(self):
        # The car creates its own specific dependencies
        self.engine = V8Engine()
        self.wheels = RacingWheels()
        self.steering = PowerSteering()
        # ... methods to operate the car
```

The team has found that creating different types of cars (e.g., an electric sedan) requires creating entirely new car classes or modifying existing ones, making the system rigid and difficult to expand.

**Part A:** What is the fundamental design problem in this approach? Explain the concept of "tight coupling" in the context of the Car class and its dependencies (Engine, Wheels, Steering).

**Part B:** Explain the concept of Dependency Injection (DI). How can DI be used to solve this problem and decouple the Car from the specific types of components it uses? Provide a conceptual code example of how you would refactor the Car class to use DI.
