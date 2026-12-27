# 2025-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Software Engineering  
(CS3009)  
Date: 24th May 2025  
Course Instructor(s)  
Dr. Nouman Azam / Usama Musharaf  

Final Exam  
Total Time (Hrs): 3  
Total Marks: 100  
Total Questions: 5  



Attempt all the questions.  

**Important Note:**  
Whichever question you attempt first, you must complete all of its parts (a, b, c, etc.) together. If you are unsure about any answer at the moment, leave that space blank and return to it later. Marks will be deducted if you do not follow this protocol.  

---

**CLO 1: Select an appropriate software development process for a software project.**  

**Q1: Short answers required.**  
Marks: [10]  

What is the relationship between cost of change at the later stage in development in agile versus conventional software process models. Concretely answer which model has more and which model has less (don’t write stories). Draw a diagram if possible.  

Why is Agile considered more suitable for time-to-market sensitive projects compared to traditional models?  

Do you think microservices-based development is supported by Agile development? If yes, then how?  

---

**CLO 2: Demonstrate various project management principles and techniques.**  

**Q2: Software Project Management**  
Marks: [24]  

a. A company invests $500,000 in a new project. Over 5 years, the project generates an average annual profit of $75,000. Calculate the ROI and determine if the investment is justified, given the company’s minimum acceptable ROI threshold is 12%.  

b. A company is evaluating three projects, namely, A, B, and C with the following annual cash flows (in $):  

[Text cut off at bottom of page]  

Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

| Year | Project A | Project B | Project C |
|------|-----------|-----------|-----------|
| 0    | -100,000  | -150,000  | -200,000  |
| 1    | 30,000    | 80,000    | 80,000    |
| 2    | 40,000    | 60,000    | 70,000    |
| 3    | 50,000    | 40,000    | 60,000    |
| 4    | 20,000    | 30,000    | 50,000    |

Calculate the payback period for each project and rank them from most to least attractive based on payback.

c. Discuss the basic steps involved in risk management framework.

**CLO 3: Design architecture of a software system by choosing the most appropriate architecture styles.**

---

**Q:3 Software Architecture and Quality: (Discuss it in a bit detail)**  
**Marks: [30]**

a. In the context of the 4+1 View Model, discuss which UML diagrams are used for each software view.

b. Discuss the principles of REST architectural style. How REST architectural style helps in developing a performant and scalable application.

c. It's not always necessary that scaling up of resources (e.g. processors) leads to a better performance; sometimes we observe a decline in performance, or may get even worse results. Write about those two factors that may be a cause of decline in performance.

d. As a software quality engineer, you are responsible for optimizing the performance of a web application that has recently experienced a significant increase in user traffic. Users have reported slow response times and occasional timeouts during peak hours. Your goal is to identify and address performance bottlenecks to improve the overall user experience.

- What principles would you use to optimize the application’s performance.
- What metrics would you use to measure and analyze the application’s performance.

e. Software reliability is defined as the probability of failure-free operation of a software system for a specified time in a specified environment.

- Briefly discuss the principles to achieve reliability in a system.
- What are the metrics to measure reliability of a system.

---

**CLO 4: Construct reasonable sized software in team setting with modern state of the art practices such as DevOps.**

---

**Q:4 Microservices and Dockers**  
**Marks: [20]**

a. Name some fault tolerance mechanisms in the context of microservices.

b. Why deployment of microservices can be challenging?

c. Write down the steps for containerizing an application using docker. Also, discuss the purpose of docker-compose.

---

Spring 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

d. Write a docker file for containerizing a simple web application developed in HTML, CSS, and javascript.  

---

**CLO 5: Design test cases for a software system.**

---

**Q:5 Software Testing:**  
**Marks: [16]**

a. Suppose as a software tester, you might be asked to generate test cases from a requirement document. In the requirement document, you will find use cases and activity diagrams. Consider the scenario of the Flight Management System in which the system has to maintain a policy regarding adding passengers to the flights. Flights may be of different types i.e. Economy and Business flights. Both VIP passengers and regular customers may be added to economy flights, but only VIP passengers may be added to business flights. Consider the activity diagram given below for your reference. Your task is to write test cases according to decision table-based testing strategy.


![Activity diagram for adding passengers to flights: Start → "Adding passenger to the flight" → decision "Flight type?" → (Yes: Economy) → decision "Is passenger VIP?" → (Yes: "Approve Request", No: "Approve Request") → (No: Business) → decision "Is passenger VIP?" → (Yes: "Approve Request", No: "Reject Request") → End](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Start] --> B["Adding passenger to the flight"]
    B --> C{Flight type?}
    C -->|Yes| D[Economy]
    C -->|No| E[Business]
    D --> F{Is passenger VIP?}
    E --> G{Is passenger VIP?}
    F -->|Yes| H[Approve Request]
    F -->|No| H
    G -->|Yes| H
    G -->|No| I[Reject Request]
    H --> J[End]
    I --> J
```

- The diagram starts with "Start" and ends with "End".
- The decision "Flight type?" branches to "Economy" (Yes) or "Business" (No).
- For both "Economy" and "Business", the next decision is "Is passenger VIP?".
- If VIP (Yes), the request is approved; if not (No), only "Business" leads to rejection, while "Economy" still approves.
- All paths converge to "End".

</details>

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

b. Consider the following code snippet and draw a control flow graph. Also calculate the value of cyclomatic complexity.

```text
1.  if a <= 0 or b <= 0 or c <= 0:
2.      print("Invalid sides")
3.  if a == b and b == c:
4.      print("Equilateral")
5.  elif a == b or b == c or a == c:
6.      print("Isosceles")
7.  else:
8.      print("Scalene")
9.  end;
```



------------------------------------------GOOD LUCK------------------------------------------
