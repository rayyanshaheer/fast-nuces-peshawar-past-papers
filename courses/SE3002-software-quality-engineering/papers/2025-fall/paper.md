# 2025-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Software Quality Engineering (SE3002)  
**Sessional-I Exam**  
Date: September 22, 2025  
Course Instructor(s): Dr. Muhammad Tahir  
Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 5  


Do not write below this line.  

Attempt all the questions.  

---

**CLO 1 Outline software testing and software quality assurance principles.**  

**Q1.** A retail company develops an e-commerce website. During the project, the following situations occur:  
a) The team invests in training sessions on secure coding practices to reduce vulnerabilities.  
b) Before release, the QA team performs extensive automated regression testing and code reviews.  
c) During integration testing, a critical checkout bug is discovered, requiring several developer-days to fix.  
d) After launch, customers complain that orders occasionally fail, leading to refunds and customer support calls.  

For each situation, identify which Cost of Quality (CoQ) category it belongs to, and briefly explain why. [8 marks]  

---

**CLO 1 Outline software testing and software quality assurance principles.**  

**Q2:** A new university portal allows students to register for courses. Students report that although they can successfully register (functionality works), the system takes 30 seconds to load during peak times.  

What type of quality requirement is violated here? Explain. [5 marks]  

---

**CLO 1 Outline software testing and software quality assurance principles.**  

**Q3:** A company follows ISO 9001 processes; trains staff and conducts process audits. Later, it also runs final system tests before release.  

Which activities are Quality Assurance, and which are Quality Control? [4 marks]  

---

**CLO 2 Prepare test case and test suites for completely testing all aspects of a system under test (SUT)**  

---

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

Q4: What is the difference between inspection and walkthrough in static testing? [5 marks]

CLO 2 Prepare test case and test suites for completely testing all aspects of a system under test (SUT)

Q5: A login page requires:  

- Username (cannot be empty).  
- Password (min 8 characters, at least 1 number, 1 uppercase letter).  

Design three test cases to check valid and invalid inputs. [8 marks]

<!-- page 3 -->

**National University of Computer and Emerging Sciences**  
**Peshawar Campus**

---

**Software Quality Engineering (SE3002)**  
**Date:** November 06, 2025  
**Course Instructor(s):** Dr. Muhammad Tahir  
**Sessional-II Exam**  
**Total Time (Hrs):** 1  
**Total Marks:** 30  
**Total Questions:** 6  

---

**Roll No**  
**Section**  
**Student Signature**

---

**Do not write below this line.**

**Attempt all the questions.**  
**Other words used instead of technical words will not be accepted.**

---

**CLO 1 Outline software testing and software quality assurance principles.**

**Q1. What is code obfuscation? [2 marks]**

---

**CLO 1 Outline software testing and software quality assurance principles.**

**Q2. You receive the following Python module written by a developer who used heavy obfuscation to “protect intellectual property.” Your task is to make it self-documenting, readable, and maintainable without changing behavior. [8 marks]**

```python
def c(x):
    for i in range(len(x)):
        if x[i] % 2 == 0:
            x[i] = x[i] // 2
        else:
            x[i] = x[i] * 3 + 1
    return x
```

---

**CLO 2 Prepare test case and test suites for completely testing all aspects of a system under test (SUT)**

**Q3: During requirements review for an online learning portal, the following requirement statements are identified:**

1. “The system should store student progress automatically every few seconds.”
2. “The portal should be user-friendly.”
3. “The quiz results must be shown quickly after submission.”

**You need to:**

a) Identify which of these statements are ambiguous or unverifiable and explain why.  
b) Rewrite each ambiguous statement to make it clear, measurable, and testable. [6 marks]

---

**Department of Computer Science**  
**Fall 2025**

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO 3 Compile findings of a quality assurance cycle.**  

**Q4:** During testing, you find that changing one module breaks five others. What metric would you analyze to quantify this problem, and what design principle does it violate? [6 marks]  

**CLO 3 Compile findings of a quality assurance cycle.**  

**Q5:** The design team reports an increase in user complaints about confusing navigation and inconsistent menus. Which FURPS element does this problem relate to, and how should QA address it? [3 marks]  

**CLO 3 Compile findings of a quality assurance cycle.**  

**Q6:** You are part of the QA team for a smart healthcare monitoring system that continuously collects patient data from wearable devices, analyzes it in real time, and stores it in the cloud for doctors to review. During system evaluation, the following quality priorities are identified by stakeholders:  
a) Reliability – the system must operate continuously without failure.  
b) Efficiency – real-time data analysis must have minimal delay.  
c) Security – sensitive patient data must be protected.  
d) Usability – doctors and nurses should find the dashboard easy to use.  
e) Maintainability – frequent updates are expected as medical standards evolve.  

You need to:  
a) Identify two direct relationships among the given quality factors.  
b) Identify two inverse (conflicting) relationships among these factors.  
c) Suggest one neutral relationship (no significant effect).  

[5 marks]
