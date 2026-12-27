# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Software Construction and Development  
(SE3001, SE3005)  
Date: 22nd Dec 2025  
Course Instructor(s)  
Dr. Bilal Jan  

Final Exam  
Total Time (Hrs): 3  
Total Marks: 60  
Total Questions: 5  



Attempt all the questions. All questions carry equal marks, each question of 15 marks.  

**CLO #1: Understand the role of design and its major activities within the OO software development process, with focus on the Unified process.**

---

**Q1: Question 1: Case Study → The "Hasty Optimistic" Startup**

**Scenario**  
You have been hired as a Lead Consultant for "StreamLine," a video streaming startup. Two years ago, the company was founded by three young 5th-semester university students who were excellent coders. To beat competitors to market, they adopted a "Code First, Think Later" approach. They immediately started writing Python and JavaScript code based on their brainstorming sessions, skipping any formal design phase.  

Initially, the app worked well for 100 users. However, the platform now has 500,000 users, and the system is struggling to manage both existing services and add new features.  

- **The Current State**: The codebase is one massive file of 50,000 lines.  
- **The Problem**: When the CEO asked to add a "Dark Mode" feature, the developers said it would take 3 months because the user interface logic is tightly mixed with the database logic.  
- **The Crash**: Last week, a developer tried to fix a typo in the "Login" function, which inexplicably caused the "Payment Gateway" to stop working for 4 hours.  
- **Onboarding**: New developers quit within weeks because they cannot understand how the system works: there is no documentation or blueprint; only raw code.  

---

Based on the scenario above, answer the following:

**A) Consequences of having No Software Architecture:**  
Analyze the "StreamLine" failure. Specifically, identify three distinct symptoms in the scenario that prove the absence of a Software Architecture. Explain why skipping the architecture phase led to these specific technical failures.

**B) The Definition & Role:**  
Define Software Architecture (SA) in this context and explain its role as the bridge between the business requirements (the CEO's ideas) and the actual implementation (the code).

**C) Mapping Thoughts to Language:**  
The founders moved directly from "Brainstorming" to "Coding." What is the crucial "missing" step? Explain the concept of "Mapping thoughts to a Computer Language."

---

Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

link" or "abstraction layer" that "StreamLine" ignored? How does a Good SA facilitate this mapping process better than raw coding?  

D) Characteristics of Good SA:  
If you were to redesign "StreamLine" from scratch, list four characteristics that would define a "Good Software Architecture" for this system, ensuring the problems mentioned in the scenario (rigidity, fragility, un-maintainability) do not happen again.  

CLO#2: Develop OO design models and refine them to reflect implementation details.  

---

Q2: The Notification System Refactoring  

Part A: Concept & Diagnosis  

Consider the following Python code snippet for a customer notification system:  

```python
class EmailService:
    def send_email(self, message):
        # Imagine this connects to a real SMTP server
        print(f"Sending Email: {message}")

class NotificationManager:
    def __init__(self):
        # Direct instantiation inside the constructor
        self.email_service = EmailService()

    def notify_user(self, message):
        self.email_service.send_email(message)

# Usage
manager = NotificationManager()
manager.notify_user("This is a test email")
```  

1. Identify the Dependency: In the code above, which class is the "dependent" and which/what is the "dependency"?  

2. The Problem: Explain why the NotificationManager class is considered "Tightly Coupled".  

3. Impact Analysis: Briefly explain how this tight coupling negatively affects the system in the following two areas:  
   i. Unit Testing: Why is it difficult to write a unit test for NotificationManager in isolation?  
   ii. Reusability: If we wanted to use NotificationManager to send SMS messages instead of Emails, why does the current design fail?  

Part B: The Solution (Dependency Injection)  

Refactor the NotificationManager class using Dependency Injection (DI) to solve the problems identified in Part A.  

1. Rewrite the Code: Rewrite the NotificationManager class to use Constructor Injection. Show how the dependency is now provided to the class rather than created inside it. When you rewrite the code, make sure you follow the Clean Coding concepts learned during the course.  

2. Inversion of Control (IoC): Explain the concept of Inversion of Control in the context of your refactored code. Who (or what) is now responsible for creating the EmailService object?  

Part C: Types & Advantages  

Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Faisalabad Campus

1. Types of DI: Apart from Constructor Injection, list and briefly explain two other types of Dependency Injection.

2. Benefits: Explain how your refactored code in Part B specifically achieves "Simplified Configuration" and "Loose Coupling."

CLO #3: Evaluate different architectures for a medium size software.

Q 3. The Dynamics of E-Type System Evolution

Lehman laws of software evolution:

In his 1996 paper, M.M. Lehman revisited his laws of software evolution, stating that they specifically relate to "E-type" systems i.e. software that solves a problem or implements an application in the real world. He argued that the evolution of these systems is driven by feedback. Keeping in view the concepts and laws proposed and revisited by Lehman, answer the following.

A. Defining the E-Type system:
   i. Define what an E-type system is.
   ii. According to Lehman, why is the evolution of an E-type system inevitable? In your answer, explain the concept of the "mismatch" between the software and its operational domain, and how the act of installing the software itself contributes to this mismatch.

B. The Laws of Change and Complexity:
   i. State and describe the Law of Continuing Change (Law I) and the Law of Increasing Complexity (Law II).
   ii. Lehman mentions "anti-regressive work" in the context of Law II. Explain what this work is and why it is essential. What happens to the "progressive effort" (effort available for new features) if this anti-regressive work is neglected?

The Feedback System (Law VIII):
   i. The 8th Law states: "E-type Programming Processes constitute Multi-loop, Multi-level Feedback systems."
   ii. Explain why this view explains the failure of many "local" process improvements (like simply introducing a new programming language or tool) to produce "global" benefits. How does the feedback nature of the system constrain the impact of these individual innovations?

CLO #4: Implement design model using an OO programming languages.

Q4: Question: Software Configuration Management (SCM) Strategy

Scenario:
You have been hired as the Lead Software Engineer for "GlobalTech," a company developing a complex financial software product. The development team is distributed across three different countries. Recently, the team has faced several critical issues:

1. A developer accidentally overwrote a colleague's critical bug fix because they were working on the same file simultaneously.
2. The testing team wasted three days testing a build that did not actually contain the latest features they were supposed to verify.
3. A customer reported a critical bug, but the support team could not reproduce it because they didn't know exactly which version of the code the customer was running.

To solve these problems, you need to implement a robust Software Configuration Management (CM) process.

Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Hussainiwala Campus

Questions:

1. Core Activities:  
   Define Software Configuration Management and explain its four principal activities. For each activity, describe how it would specifically address one or more of the problems listed in the scenario above.

2. Version Management (Codelines vs. Baselines):  
   Effective version control relies on understanding the structure of your code history.
   i. Explain the difference between a Codeline and a Baseline.  
   ii. Explain the difference between a version and a release, when a new release or a version to an existing software is made?

3. System Building:  
   Explain the process of System Building. Why is simply compiling the source code often insufficient to create a working product? List the other essential elements (besides source code) that must be included to create a complete, executable system.

4. Change Management Process:  
   Describe the standard workflow for a Change Management Process, starting from the initial request to the final implementation. What is the role of a Change Control Board (CCB) in this workflow, and what key factors should they consider when deciding whether to approve or reject a proposed change?

5. Continuous Integration:  
   You are considering implementing Continuous Integration (CI) to improve the team's efficiency.
   i. Explain the concept of CI.  
   ii. What are the primary benefits of CI for a distributed team like "GlobalTech"?

CLO # 4 Implement design model using an OO programming language.

Q5: Scenario:
A software development team is transitioning from a completely manual workflow (using sticky notes for planning, emailing code for sharing, and manually compiling/deploying applications) to an automated Azure DevOps environment.

Task:
Provide a detailed explanation of the five fundamental Azure DevOps building blocks required to modernize this workflow. For each of the following services, explain the Concept (specifically what manual process it replaces) and the Implementation (how it is efficiently used as modern approach):

1. Azure Boards
2. Azure Repos
3. Azure Pipelines - Build (CI)
4. Azure Pipelines - Release (CD)
5. Azure Test Plans

**************************Good Luck**************************

Department of Computer Science
