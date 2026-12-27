# 2023-fall-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS)-5  
**Semester:** Fall-2023  
**Time Allowed:** 1 hour  
**Course:** Software Design & Analysis (CS3004)  
**Examination:** Sessional-II  
**Total Marks:** 40 **Weightage:** 15%  
**Date:** 11 Nov 2023  
**Instructor Name:** Usama Musharaf  

---

**NOTE:** Attempt all questions.

---

## Question # 1: CLO:3  
**Marks: [20] Time: [40 mins]**

### Online Book Store:

Consider an online book store where the system should allow customers to browse books, add them to their cart, and make purchases. Each book has attributes such as title, author, price, and quantity in stock. Customers can create accounts, add books to their wishlist, and review books they have purchased.

1. Identify a possible set of objects and their attributes [3].  
2. Identify possible associations between the identified set of objects [3].  
3. Draw a final design model (ready to code) based on a class diagram finalizing attributes and functions [8].  
4. Draw a sequence diagram representing how objects are interacting for any one of the use case of your own choice [6].  
   **Note:** Your sequence diagram should make sense when compared with the class diagram.

---

## Question # 2: CLO:4  
**Marks: [10] Time: [10 mins]**

- Comment on the code in terms of design flexibility and reusability. Justify your answer with a solid reason.

```java
class ClassA {
    private ClassB classB;

    public ClassA() {
        classB = new ClassB();
    }

    public void doSomethingInClassA() {
        System.out.println("ClassA is doing something.");
        classB.doSomethingInClassB();
    }
}

class ClassB {
    private ClassA classA;

    public ClassB() {
        classA = new ClassA();
    }

    public void doSomethingInClassB() {
        System.out.println("ClassB is doing something.");
        classA.doSomethingInClassA();
    }
}

public class Main {
    public static void main(String[] args) {
        ClassA objectA = new ClassA();
        objectA.doSomethingInClassA();
    }
}
```

---

## Question # 3: CLO:4  
**Marks: [10] Time: [10 mins]**

- Suppose you are designing a system for managing different types of vehicles in a transportation company. How would you use composition over inheritance to create flexible and maintainable design? Provide an example of how you would compose objects instead of relying on deep class hierarchies?

---

**GOOD LUCK!**

Software Design & Analysis (CS3004)  
1
