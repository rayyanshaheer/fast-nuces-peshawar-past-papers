# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Software Quality Engineering (SE3002)  
**Final Exam**  

Date: December 30, 2025  
Course Instructor(s)  
Dr. Muhammad Tahir  

Total Time (Hrs): 3  
Total Marks: 75  
Total Questions: 6  



Attempt all the questions.  
The answer must be from the context and topics of this course, which are covered during the class lectures. Answers from other courses will not be accepted even if correct.  
Strictly follow the instructions for each question.  

---

FAST-Care is developing a web-based Hospital Management System (HMS) to be used by a large private hospital network. The system is mission-critical and must operate 24/7.  

**The system will be used by:**  
- Patients (appointments, billing, medical history)  
- Doctors (diagnosis, prescriptions)  
- Reception staff (scheduling, billing)  
- Hospital administration (reports, analytics)  

**High-Level Functional Requirements**  
1. Patients can register and log in securely.  
2. Patients can book, reschedule, or cancel appointments.  
3. Doctors can view patient medical history and prescribe medication.  
4. Billing module generates invoices and accepts online payments.  
5. Admin users can generate daily, weekly, and monthly reports.  

**Non-Functional Requirements**  
- System must support 5,000 concurrent users  
- Average response time < 2 seconds  
- Availability 99.9%  
- Sensitive data must be encrypted  
- System must be maintainable and scalable  

**During initial testing, several issues were observed:**  
- Appointment booking occasionally fails under load  
- Reports take too long to generate  
- Some requirements are vaguely documented  
- Testers found late defects that originated in requirements  

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

---

**CLO 1 Outline software testing and software quality assurance principles.**

**Q1: Answer the following questions briefly in the context of given scenario.**

**(a)** Define Software Quality and Software Quality Assurance (SQA). Explain their relevance to FAST-Care by providing at least 3 points. Answer should not exceed 7 lines of hand-written text.  
[2 + 2 + 3 = 7 marks]

**(b)** Differentiate between Quality of Design and Quality of Conformance with examples from FAST-Care. Answer should not exceed 6 lines of hand-written text.  
[2.5 + 2.5 = 5 marks]

**(c)** Using the FAST-Care Hospital Management System scenario, explain the relationship between Error, Fault, Defect, and Failure. Your answer must clearly distinguish between what is observable from the scenario and what can only be logically inferred.  
[4 + 2 + 2 = 8 marks]

**CLO 2 Prepare test case and test suites for completely testing all aspects of a system under test (SUT).**

**(d)** Identify five testable requirements from FAST-Care.  
[5 marks]

**(e)** Design test cases for the Login module using Equivalence Class Testing. Provide at least 4 cases in the form of a table.  
[6 marks]

**(f)** Apply Boundary Value Analysis to password validation (8–16 characters). Provide at least 4 cases in tabular format.  
[6 marks]

**(g)** Propose a test suite for FAST-Care. Write these tests in the context of various development stages.  
[4 marks]

**CLO 3 Compile findings of a quality assurance cycle.**

**(h)** Explain Defect Origin vs Defect Discovery in FAST-Care. Identify the software lifecycle phase(s) in which defects are observed and the phase(s) in which those defects could have been introduced. How can you relate Defect introduction and Defect Discovery to the Chaos Zone.  
[3 + 3 + 4 = 10 marks]

**(i)** How could inspections have reduced defects in FAST-Care? Identify at least 2 phases where inspection could have helped. Answer should not exceed 3 lines of hand-written text. [5 marks]

**CLO 1 Outline software testing and software quality assurance principles.**

**Q2:** A development team reports that fixing bugs in a legacy system takes significantly longer than expected. The system works correctly, but the source code uses inconsistent naming conventions, irregular indentation, and mixed brace styles. Which single software quality attribute is primarily affected by this situation?  
[2 marks]

---

Fall 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO 2 Prepare test case and test suites for completely testing all aspects of a system under test (SUT).**

**Q3:** A software system has 200 modules. After the first testing cycle, you observe that most of the reported defects are coming from only 40 modules.  
**(a)** Name the testing principle that best explains this observation.  
**(b)** Based on that principle, what should the test team do next to maximize defect detection in limited time? Provide details.  
**(c)** Now assume a different situation: defects are found uniformly across all 200 modules (i.e., no small subset dominates). In that case, what kind of testing approach should be performed, and why?  

[2 + 3 + 3 = 8 marks]

---

**Q4:** A banking application has 25 functional requirements. During system testing, testers verify 20 requirements completely. However, automated tools report that only 65% of the source code has been executed. Based on this scenario, which type of coverage is higher, and which type is lower?  

[3 marks]

---

**Q5:** All modules of an e-commerce system are integrated at once, and testing starts only after full integration. Debugging later becomes difficult because failures cannot be easily traced to specific modules. Which testing strategy is being used here?  

[2 marks]

---

**CLO 3 Compile findings of a quality assurance cycle.**

**Q6:** A performance defect is introduced when developers misinterpret scalability requirements. The defect is detected only during system testing under heavy load.  
Identify:  

- The defect origin phase  
- The defect discovery phase  

[4 marks]

---

Fall 2025  
Department of Computer Science
