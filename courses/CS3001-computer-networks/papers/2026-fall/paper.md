# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

Computer Networks (CS3001)  
S-2 Exam Fall-26  
Date: 29/10/2026  
Course Instructor(s)  
Mr. Khizar Mukhtiar  
Total Time (Hrs): 1  
Total Marks: 35  
Total Questions: 3  

########  
########  

Attempt all the questions.  
Important instructions: Write question 1 on page 2 & 3 of the answer booklet. Question 2 on page 4 and question 3 on page 5 & 6 (if required). Keep your answers concise and to the point, excessive writing will result in the deduction of marks.  

**CLO # 2: Demonstrate the basics of network concepts using state-of-the-art network tools.**  

**Q1: Consider the scenario below:**  
Gustavo Fring wants to send a very important secret message to Walter White using UDP at the transport layer. The data is broken down into the following 16-bit integer words:  

- Word 1: 01100011 01101111  
- Word 2: 01101111 01101011  
- Word 3: 00110101 00110000  
- Word 4: 00110000 01101100  
- Word 5: 01100010 01110011  

a) Calculate the resulting checksum. Note: Direct answers without steps will not be acceptable. [5 marks]  
b) Explain, in no more than 2 lines, why UDP is unsuitable in this scenario, even though Gustavo secures (i.e. encrypts) the data at the application layer. [2 marks]  
c) Discuss whether an alternative protocol could be used instead, and explain which mechanisms in that protocol makes it suitable. Your answer should not exceed 5 lines. [7 marks]  
d) For the protocol chosen in part (c), briefly explain in 4 lines whether congestion control is handled, and if so, how. [6 marks]  

**Q2: Write the mathematical proof, along with a brief explanation of 2 lines, that shows why the maximum distribution time for a file of size F, to be provided to N users, is less in a peer-to-peer architecture than a client server one. Assume that all the clients have the same throughput and server’s upload rate capacity is constant. [5 marks]**  

**CLO # 4: Apply Socket Programming (client/server) to solve various real world problems, including ensuring of data integrity.**  

**Q3: Write Python pseudocode, with comments explaining the logic, to implement a simple web proxy server using sockets. Your program should perform the following steps:**  
i. Receive an HTTP request from a client.  
ii. Forward the request to the origin server.  
iii. Receive the response from the origin server.  
iv. Relay the response back to the client.  
Note: Your solution should focus exclusively on the proxy server implementation, code for the client and origin server is not required. It may help to recall which transport layer protocol is used by HTTP. [10 marks]  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Computer Networks (CS3001)**  
Date: 19/09/2026  
Course Instructor(s)  
Mr. Khizar Mukhtiar  

S-1 Exam Fall-26  
Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 3  

Roll No  
Section  
Student Signature  

Attempt all the questions.  

---

**CLO #1: Describe utilization of network protocol concepts vis-a-vis OSI and TCP/IP stack.**

1. Consider the scenario below:  
   Assume you are a journalist and your friend Alice works for EvilCorp Inc. She desperately wants to give you information about their recent evil deeds, unfortunately, she cannot move data out of the organization physically, as USB ports are locked down, nor via email because EvilCorp also scans all e-mails.  

   Answer the following questions:  
   I. Develop three strategies for how Alice could send information using HTTP when accessing a website. Make sure that any relevant assumptions are also included. [7.5 marks]  
   II. Explain how this data travels down the OSI model and why must Alice and the receiving end strictly follow the model. [2.5 marks]  

---

**CLO #2: Demonstrate the basics of network concepts using state-of-the-art network tools.**

2. Consider the scenario below:  
   An organization has 13 employees connected to an internal 20 Gbps LAN that includes a local web cache server. The organization also has a throughput of 75 Mbps that connects to the Internet. On average, each user requests files of size 5000 kbits every second. Only nine percent of these requests are satisfied locally while the rest are fetched from servers across the public Internet which experiences an average Round-Trip Time (RTT) of 5 seconds.  

   Answer the following questions  
   I. Calculate the network data rate and link usage. [5 marks]  
   II. Determine the resulting average end-to-end delay for a user request, explicitly stating any assumptions required for a full delay analysis. [5 marks]  
   **NOTE: Direct answers without steps are not acceptable for this question.**

3. Consider the scenario below:  
   Eliot sends an email from mr.robot@ecorp.org to Michael at michael@dundermifflin.com.  

   Answer the following questions:  
   I. Describe the complete process involved in delivering the email from Eliot to Michael, starting from Eliot sending an email and ending when Michael receives the email. Also explain the role of the email protocol in transferring the email between mail servers. [5 marks]  
   II. Also explain how DNS is used to determine the IP address of the appropriate mail server for dundermifflin.com, including the role of MX records and A records. [5 marks]  

---

Fall 2026  
Department of Computer Science
