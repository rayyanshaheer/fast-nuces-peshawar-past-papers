# 2024-fall

National University of Engineering & Technology

Computer Networks (CS3001)  
Date: September 23rd 2024  
Course Instructor  
Bilal Khan  

Sessional-I  
Total Time: 1 Hours  
Total Marks: 25  
Total Questions: 04  
Semester: Fall-2024  
Campus: Peshawar  

---

Student Name  
Roll No  
Section  
Signature  

---

**CLO#1: Explain the basic concepts of TCP/IP layers and the functionalities of each layer.**  

**Question 1:**  
[5 Marks]  
Imagine a scenario where a web server transmits data to a smartphone, as shown in the below diagram. The Server and smartphone are connected via a store-and-forward router and are communicating using OSI reference model. The data starts its journey from the server, passes through the router and finally reaches the smartphone. You are required to label the diagram to show how the data traverses the layers of the OSI reference model at server, router and smartphone.


![Diagram showing Server, Router, and Client with connecting lines](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Server] --> B[Router]
    B --> C[Client]
```

- The diagram shows a linear network topology with three components: Server, Router, and Client.
- Each component is connected by a straight line, indicating a direct link.
- The Router is centrally positioned between the Server and the Client.

</details>


---

**CLO#1: Explain the basic concepts of TCP/IP layers and the functionalities of each layer.**  

**Question 2:**  
[5 Marks]  
Suppose two hosts, host 1 and host 2, are connected with each other via a store-and-forward router. Bandwidth of the first and second hop is 500Kbps and 1000Kbps, respectively. Host 1 is sending two files, F1 and F2 of sizes, 1Mb and 2Mb, respectively to Host 2. How long does it take to transmit both files from host 1 to host 2 if message segmentation is used assuming the size of each segment is 500kb. Note that we ignore processing, queueing and propagation delay.  
Provide timeline diagram for your solution.

---

**CLO#1: Explain the basic concepts of TCP/IP layers and the functionalities of each layer.**  

**Question 3:**  
[5 Marks]  
Briefly explain what are the three services that a transport layer of the internet may provide to the application layer?

---

**CLO#1: Explain the basic concepts of TCP/IP layers and the functionalities of each layer.**  

**Question 4:**  
[10 Marks]  
A web browser from the client downloads a base html page from a web server. The distance between client and server is 5000km. Assume that the size of the page is 2MB and the data rate of the link is 250kbps. Further assume the base page contains four referenced objects of negligible size.  
You are required to compute the total delay (in seconds) to fetch the home page from server along with the four referenced objects. Note that serial non-persistent http connection is used and zero processing and queueing delay is considered.  
Note: Provide timeline diagram for the solution labelling all the events.
