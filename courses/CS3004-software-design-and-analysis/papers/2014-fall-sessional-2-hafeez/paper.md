# legacy-unsorted

**Program:** ____________ (e.g. EE12ABC)  
**Semester:** FALL – 2014  
**Time Allowed:** 1:00 hour  
**Course:** _Object Oriented Analysis & Design (OOAD)_  
**Examination:** Sessional - II  
**Total Marks:** 40  
**Weightage:** 15  
**Date:** 31-10-2014  
**Instructor:** Dr. Hafeez  

---

**NOTE:** Attempt all questions.

---

## Question # 01: Give short answers of the following questions? [Marks: 05x4]

1. What are the motivations of creating a Domain Model?  
2. What is Cohesion property of a software module? Which one will you prefer, high or low cohesion? Give one example.  
3. What is Coupling property of software modules/layers? What is the difference between loosely coupled and tightly coupled layers?  
4. What are operation contracts? Why do we write them? Write sections of an operation contract with short description of each?

---

## Question # 02: Consider the following object oriented system organized in layers. The user interface layer contains StudentViewFrame and FacultyViewFrame classes whereas domain object layer has MessageBoard class. The StudentViewFrame and FacultyViewFrame classes register by adding them to the list of observers that want to be notified when a new message is posted to the MessageBoard. When a Message is added to the MessageBoard, it iterates over its list of observers and notifies them that the event has occurred.

Write Java code for the following three classes that implements this scenario by ensuring loose coupling from lower layer to higher layer? [Hint: Use Observer Pattern (with PropertyChangeListener interface)]  

[Marks: 20]


![Diagram showing User Interface Layer with StudentViewFrame and FacultyViewFrame, connected via dashed arrow to Domain Object Layer containing MessageBoard with attribute message: String](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph "User Interface Layer"
        StudentViewFrame
        FacultyViewFrame
    end

    subgraph "Domain Object Layer"
        MessageBoard[MessageBoard]
        MessageBoard -->|message: String| message
    end

    FacultyViewFrame --> MessageBoard
    MessageBoard -.-> StudentViewFrame
```

- The dashed arrow from `MessageBoard` to `StudentViewFrame` indicates a dependency or observation relationship (e.g., event listener or observer pattern).
- The solid arrow from `FacultyViewFrame` to `MessageBoard` suggests a direct interaction or data access.
- `MessageBoard` is modeled as a class with a single attribute `message: String`.

</details>


---

**National University**  
of Computer & Emerging Sciences Peshawar Campus  

**IZIST**  
![Logo](https://example.com/logo.png)  <!-- Placeholder for logo; actual image not transcribed -->

<!-- page 2 -->

# Section II

[Marks: 6+10+10]

## Question # 02)

A. In Supplementary Specification (SS) artifact which type of functional requirements are listed? Give 3 examples of functional requirements for any generic software system that you will list there.

B. What is a Use case? How you identify use cases from a given problem description? Write down the format of fully dressed use case with one-line description of each element.

C. Consider the following identified conceptual classes of the ATM case study. Create domain model of these classes which includes associations, attributes, as well as cardinality among associations:

- Withdrawal
- Deposit
- Transfer
- Account Information
- Transaction
- ATM
- Log
- Card Reader
- Session

## Question # 03)

[Marks: 8+6+10]

A. When will you use Inheritance, Dependency, Aggregation and Composition relationships among objects? Elaborate using appropriate examples of related objects and use UML notations to denote them.

B. What are Coupling & Cohesion properties of a software system? Give one example of each.

C. Sketch a complete UML sequence diagram and collaboration diagram that will translate into the following Java code (assume ClockStarter object has an external call):

```java
public class ClockStarter {
    public void startClock(boolean flag) {
        if (flag == true) {
            Thread t = new Thread(new Clock());
            t.start();
            // asynchronous call to the 'run' method on the Clock
            System.runFinalization();
            // example follow-on message
        }
        // ...
    }
    // objects should implement the Runnable interface
    public class Clock implements Runnable {
        public void run() {
            while (true) // loop forever on own thread
            {
                // ...
            }
        }
        // ...
    }
}
```

Object Oriented Analysis & Design

<!-- page 3 -->

Question # (04)                                                                 [Marks: 15]

Consider the following object oriented system organized into layers. The user interface layer contains StudentViewFrame and FacultyViewFrame classes whereas domain object layer has MessageBoard class. The StudentViewFrame and FacultyViewFrame classes register by adding them to the list of observers that want to be notified when a new message is posted to the MessageBoard. When a Message is added to the MessageBoard, it iterates over its list of observers and notifies them that the event has occurred.

Write java code for the following three classes that implements this scenario by ensuring loose coupling from lower layer to higher layer? [Hint: Use Observer Pattern (with PropertyChangeListener interface)]


![UML diagram showing User Interface Layer with StudentViewFrame and FacultyViewFrame, connected to Domain Object Layer with MessageBoard class containing attribute 'message: String'](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph "User Interface Layer"
        StudentViewFrame
        FacultyViewFrame
    end

    subgraph "Domain Object Layer"
        MessageBoard[MessageBoard]
        MessageBoard --> message: String
    end

    FacultyViewFrame --> MessageBoard
    StudentViewFrame -.-> MessageBoard
```

- The dashed arrow from `StudentViewFrame` to `MessageBoard` indicates a dependency or observation relationship (e.g., event listener or passive update).
- The solid arrow from `FacultyViewFrame` to `MessageBoard` suggests direct interaction or data access.
- `MessageBoard` is a class with a single attribute `message: String`.

</details>


Question # (05)                                                                 [Marks: 03+12]

A. Write UML notations to represent the following relationships
   i. Active Object B implements interface A and extends class C.
   ii. Use LollyPop notation to show Class C has dependency on interface A when it collaborates with class B objects.
   iii. Class B and class A has aggregation relationship.

B. What is a design pattern? For the following design patterns give their problem and solution statement; also for each pattern list the software qualities it will ensure and comment on why it will achieve those qualities?
   i. Creator Pattern
   ii. Information Expert Pattern
   iii. Controller Pattern
   iv. Protected Variation Pattern
   v. Pure Fabrication Pattern
   vi. Indirection Pattern

Object Oriented Analysis & Design                                                                 Page 3 of 3
