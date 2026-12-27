# 2026-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

Q3. Samina is a 30-year-old woman living in a rural district of Punjab. In her village, residents often complain that local development funds go to “visible projects” (inauguration events, short road patches) while basic needs like clean drinking water, a working dispensary, and safe transport for girls to college remain ignored. Samina discusses these issues at home and on WhatsApp, but she has never voted, has never attended a village or union council meeting, and has avoided joining a community group collecting residents’ complaints to present to local officials. When her friend encourages her to participate, Samina replies:

> “What difference does it make? People like us don’t matter. Decisions are already made. If I speak up, nothing will change.”

(a) Identify the psychological barrier Samina is experiencing. Name the most relevant concept that best explains her mindset, and explain two causes that can produce this mindset in communities like hers.  
[5 marks]

(b) Design a realistic two-step action plan that could move Samina from “only discussing” to “taking part,” without putting her at risk. Your plan must include:  
[5 marks]  

- Step 1: one low-effort action she can take within one week  
- Step 2: one collective/community action she can take within one month  

For each step, explain why it would work on someone with Samina’s mindset.

Total Marks: 10 | Time: 20 minutes  

Good luck!

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Parallel and Distributed Computing (CS3006)  
**Final Exam**  

Date: December 18, 2026  
Course Instructor(s): Dr. Ali Sayyed, M. Zulqarnain  
Total Time (Hrs): 3  
Total Marks: 100  
Total Questions: 3  
Semester: Fa 2026  


---

Do not write below this line.  

**Attempt all the questions.**  

---

## CLO 1: Demonstrate understanding of various concepts involved in parallel and distributed systems  

### Question 1  
**12+8 = 20 Marks**  
**Estimated time 40 Min**  

---

**a.** A state irrigation department runs a distributed control system to manage water flow across its canal network. Three field stations, S1, S2 and S3, control pumps, sluice gates, and water level sensors along the canals, and each one needs accurate, consistent timestamps so that gate openings, pump schedules, and flow readings can be coordinated. Each station runs on its own local clock, and because of clock drift these clocks can gradually fall out of step. To keep them aligned, the department uses a central Network Time Protocol (NTP) server at its head office. To synchronize, each station sends a request to the NTP server, and four timestamps are captured during every exchange:  

| Timestamp               | S1         | S2         | S3         |  
|-------------------------|------------|------------|------------|  
| T1 Request sent by station | 10:00 am   | 11:00 am   | 12:00 pm   |  
| T2 Request received by server | 10:04 am   | 11:10 am   | 12:16 pm   |  
| T3 Response sent by server | 10:05 am   | 11:11 am   | 12:17 pm   |  
| T4 Response received by station | 10:05 am   | 11:09 am   | 12:13 pm   |  

Complete the below table:  

| Station | offset | round-trip delay |  
|---------|--------|------------------|  
| S1      |        |                  |  
| S2      |        |                  |  
| S3      |        |                  |  

---

**b.** In a distributed system, two events E1 and E2 have Lamport timestamps L(E1) = 10 and L(E2) = 12. Can we conclude that E1 happened before E2? Why or why not? What limitation of Lamport clocks does this highlight? [8]  

---

Fall 2026  
Department of Computer Science
