# 2025-fall

**University of Computer and Emerging Sciences**  
**Peshawar Campus**

---

**Computer Networks**  
**(CS3001)**  
**Date:** Tuesday 23rd September 2025  
**Course Instructor(s):** Bilal Khan  

**Sessional Exam**  
**Total Time (minutes):** 60  
**Total Marks:** 25  
**Total Questions:** 4  

---

**Attempt all the questions.**

---

**CLO#1: Explain the basic concepts of TCP/IP layers and the functionalities of each layer.**

---

**Question 1:**  
[5 marks]  
A client is connected to a server via a switch and a router. The topology is:  
**Client ↔ Switch ↔ Router ↔ Server**  

Suppose the client transmits a message M to the server. List the network layers that the message traverses at each device (Client, Switch, Router, Server).

---

**Question 2:**  
[5 marks]  
Briefly explain what are the three services that a transport layer of the internet may provide to the application layer?

---

**Question 3:**  
[5 marks]  
A router has 4 input ports, each receiving packets of size 1000 bytes. The average arrival rate at each input port is 100 packets/sec. The router forwards all packets to a single output link of rate R=10 Mbps.  

(i) Compute the aggregate arrival rate into the output port.  

(ii) Compute the traffic intensity.

---

**CLO#2: Describe the current architecture of the Internet and the entities involved in it.**

---

**Question 4:**  
[10 marks]  
A client requests a webpage that consists of five referenced objects of negligible size from a proxy server which is connected to the origin server. The HTTP connection between client and proxy is **persistent-serial** with round trip time (RTT_a) = 10 ms. The HTTP connection between proxy and origin is **non-persistent** with round trip time (RTT_b) = 20 ms. The homepage itself and the first three referenced objects are cached at the proxy; the remaining two objects are not cached and must be fetched by the proxy from the origin server to satisfy the client’s request.

You are required to:  

(i) Draw a timeline diagram showing events at the **client**, **proxy**, and **origin server** versus time for the above stated communication. [4 marks]  

(ii) Calculate the total time (in ms) needed for the client to download all the five objects including the base page. [6 marks]

---

**Fall 2025**  
**Department of Computer Science**

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

Computer Networks (CS3001)                      Sessional II Exam  
Date: Friday 7th November 2025                   Total Time (minutes): 60  
Course Instructor(s)                             Total Marks: 15  
Dr. Bilal Khan                                   Total Questions: 3



Attempt all the questions.

**CLO#2: Describe the current architecture of the Internet and the entities involved in it.**

**Question 1:** [5 marks]

(i) What are the possible approaches a content provider can use to stream content to hundreds of thousands of simultaneous users?

(ii) What approaches are available for a CDN’s DNS server to select a “good” CDN node to stream content to a client?

**Question 2:** [5 marks]
A receiver running a UDP process has received the following segment from its sender:
Checksum: 1101011110111010
Data: 1101001100110101 0101010100001100 1111000011110000 0000111100001111
Determine whether the segment was received without transmission errors.

**CLO#3: Specify and identify inefficiencies in existing protocols, and formulate new and better protocols.**

**Question 3:** [5 marks]
Consider two hosts communicating using GBN protocol. Sequence number of segments are ranged from 0 to 4 and the size of the sending window is set to 5. Now consider that the sender has total 8 segments that it has to deliver to the receiver. The sender sends the first window full of segments which are received by the receiver. However, the first two acknowledgements sent by the receiver are lost whereas the remaining acknowledgements were corrupted. The transmission of the subsequent segments occur without any loss and error.

(a) Draw a timeline diagram to show the above sequence of events and their corresponding actions and identify any problem that occur during transmission [2 marks].

(b) Draw another timeline diagram and show how the identified problem can be remedied without compromising on the GBN performance. [3 marks]

Fall 2025                      Department of Computer Science                      Page 1 of 1
