# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Software Design and Analysis (CS3004)**  
Date: 19-September-2026  
Course Instructor(s)  
Mr. Sameed Ur Rehman  

S-1 Exam Fall-26  
Total Time (Hrs): 1  
Total Marks: 15  
Total Questions: 4  

Roll No  
Section  
Student Signature  


Attempt all the questions.  

---

**CLO #1: Understand the role of design and its major activities within the software development process.**

**Q1:** State whether software wears out over time like hardware, and explain what actually causes software to fail during its lifecycle. In your answer, briefly describe what causes the sudden jumps (spikes) in the software failure rate curve after maintenance.  
[marks 2.5]

**Q2:** Identify the main objective of the architectural design phase and how it differs from the detailed design phase. Also briefly describe how non-functional requirement such as “maintainability” is influenced by Detailed design.  
[marks 2.5]

---

**CLO #2: Apply and use UML to develop an analysis model based on requirement specifications**

**Scenario: “GreenRide- Smart Campus Bike-Sharing System”**

The university administration wants to launch GreenRide, a smart bike-sharing pilot for students and faculty across campus. The system works as follows:

- A registered rider opens the GreenRide mobile app, locates the nearest bike station on a map, and scans a QR code on a bike to unlock it. The bike’s IoT lock communicates wirelessly with the central server to verify the rider’s account status before releasing the lock.

- Once unlocked, the ride timer starts. The rider can pause a ride at any docking station without ending it, or end the ride entirely by docking the bike at any station and confirming on the app.

- When a ride ends, the system calculates the fare based on distance and duration, and attempts to auto-deduct the amount from the rider’s GreenRide wallet. If the wallet balance is insufficient, the app prompts the rider to top up before the bike lock is permitted to fully re-engage.

- A campus administrator monitors bike station capacity, flags bikes for maintenance when riders report a fault, and can adjust pricing dynamically during peak class-change hours.

- A maintenance technician receives flagged bikes, inspects them, and marks them either back in service or removed from the fleet.

This is a pilot project: the university wants the system launched before the start of next semester (a hard deadline), but it also expects requirements to change significantly once real usage data comes in particularly around pricing logic and IoT lock reliability, which the team has never integrated with before and considers the single biggest technical risk on the project.

---

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Q3:** Consider the actors Rider, Campus Administrator, Maintenance Technician, and the System itself (which auto-verifies account status and calculates fares).  
Draw a Use Case Diagram for GreenRide. Your diagram must include: all four actors listed above; at least 8 use cases (processes) drawn from the scenario; ONE `<<include>>` relationship; and ONE `<<extend>>` relationship (clearly justify, in one sentence next to the relationship, why you modeled it as include vs. extend).  
[marks 04]

---

**CLO #2: Apply and use UML to develop an analysis model based on requirement specifications**

**Q4: (a)** Draw a Context-Level DFD (Level 0 / DFD-0) for the “Unlock Bike” process, showing the Rider and the central server’s account-verification component as external entities/processes and the data flows between them (e.g., QR scan data, account status, unlock signal). Then decompose it into a Level-1 DFD showing at least 3 internal processes.  
[marks 03]

**(b)** Draw an Activity Diagram WITH SWIMLANES (one lane each for Rider and System) for the “End Ride and Auto-Deduct Fare” process. Your diagram must include: a decision node for “Is wallet balance sufficient?”; the alternative top-up path when balance is insufficient; and correct notations.  
[marks 03]

---

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

| Track Order | a) Customer logs in.  
b) Customer selects order to track.  
c) System fetches current order status from restaurant.  
d) Customer views status (Preparing, Ready, Delivered). |

**Your Task:**

a. Draw a Class Diagram for the Online Food Ordering System showing the relationships between the classes that you will identify. Your diagram should include: [12]  

- Basic attributes and methods of each class  
- Relationships (association, aggregation, inheritance if any)  

b. Draw a Sequence Diagram for the use case “Place Order” and “Track Order”. [8]  

---

**CLO 4: Apply fundamental software testing principles and techniques.**

**Q5: Briefly answer the following:** [Marks 25]  

a) Discuss the main purpose of black-box and white-box testing [5].  

b) Differentiate between unit and integration testing [5].  

c) Give examples of functional and non-functional testing [5].  

d) An online shopping website allows users to add products to a cart and place an order. If the product is in stock, the order is confirmed after successful payment. If the payment fails, the order is canceled. If the product is out of stock, the user cannot proceed to checkout. Analyze the given scenario and derive suitable test cases for the shopping system [10].  

| Test Scenario | Input / Action | Expected Result |
|---------------|----------------|-----------------|

---

Fall 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Q3:** Consider the actors Rider, Campus Administrator, Maintenance Technician, and the System itself (which auto-verifies account status and calculates fares).  
Draw a Use Case Diagram for GreenRide. Your diagram must include: all four actors listed above; at least 8 use cases (processes) drawn from the scenario; ONE `<<include>>` relationship; and ONE `<<extend>>` relationship (clearly justify, in one sentence next to the relationship, why you modeled it as include vs. extend).  
[marks 04]

---

**CLO #2: Apply and use UML to develop an analysis model based on requirement specifications**

**Q4: (a)** Draw a Context-Level DFD (Level 0 / DFD-0) for the “Unlock Bike” process, showing the Rider and the central server’s account-verification component as external entities/processes and the data flows between them (e.g., QR scan data, account status, unlock signal). Then decompose it into a Level-1 DFD showing at least 3 internal processes.  
[marks 03]

**(b)** Draw an Activity Diagram WITH SWIMLANES (one lane each for Rider and System) for the “End Ride and Auto-Deduct Fare” process. Your diagram must include: a decision node for “Is wallet balance sufficient?”; the alternative top-up path when balance is insufficient; and correct notations.  
[marks 03]

---

Fall 2026  
Department of Computer Science

<!-- page 5 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Software Design and Analysis (CS3004)**  
**S-1 Exam Fall-26**  
Date: 19-September-2026  
Course Instructor(s)  
Mr. Sameed Ur Rehman  

Total Time (Hrs): 1  
Total Marks: 15  
Total Questions: 4  

Roll No  
Section  
Student Signature  


Attempt all the questions.  

---

**CLO #1: Understand the role of design and its major activities within the software development process.**

**Q1:** State whether software wears out over time like hardware, and explain what actually causes software to fail during its lifecycle. In your answer, briefly describe what causes the sudden jumps (spikes) in the software failure rate curve after maintenance.  
[marks 2.5]

**Q2:** Identify the main objective of the architectural design phase and how it differs from the detailed design phase. Also briefly describe how non-functional requirement such as “maintainability” is influenced by Detailed design.  
[marks 2.5]

---

**CLO #2: Apply and use UML to develop an analysis model based on requirement specifications**

**Scenario: “GreenRide- Smart Campus Bike-Sharing System”**

The university administration wants to launch GreenRide, a smart bike-sharing pilot for students and faculty across campus. The system works as follows:

- A registered rider opens the GreenRide mobile app, locates the nearest bike station on a map, and scans a QR code on a bike to unlock it. The bike’s IoT lock communicates wirelessly with the central server to verify the rider’s account status before releasing the lock.

- Once unlocked, the ride timer starts. The rider can pause a ride at any docking station without ending it, or end the ride entirely by docking the bike at any station and confirming on the app.

- When a ride ends, the system calculates the fare based on distance and duration, and attempts to auto-deduct the amount from the rider’s GreenRide wallet. If the wallet balance is insufficient, the app prompts the rider to top up before the bike lock is permitted to fully re-engage.

- A campus administrator monitors bike station capacity, flags bikes for maintenance when riders report a fault, and can adjust pricing dynamically during peak class-change hours.

- A maintenance technician receives flagged bikes, inspects them, and marks them either back in service or removed from the fleet.

This is a pilot project: the university wants the system launched before the start of next semester (a hard deadline), but it also expects requirements to change significantly once real usage data comes in particularly around pricing logic and IoT lock reliability, which the team has never integrated with before and considers the single biggest technical risk on the project.

---

Fall 2026  
Department of Computer Science
