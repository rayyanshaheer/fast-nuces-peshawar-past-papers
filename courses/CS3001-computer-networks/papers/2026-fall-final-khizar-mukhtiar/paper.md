# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Computer Networks (CS3001)  
Final Exam Fall-26  
Date: 14/12/2026  
Course Instructor(s)  
Mr. Khizar Mukhtiar  
Total Time (Hrs): 3  
Total Marks: 100  
Total Questions: 6  

Roll No  
Section  
Student Signature  


Attempt all the questions.  
Please keep your answers to the point and precise. Excessive writing will result in the deduction of marks.  

**CLO 1: Describe utilization of network protocol concepts vis-a-vis OSI and TCP/IP stack**  

**Q1:** DHCP spoofing is a network attack in which an attacker intercepts DHCP broadcasts on a local area network and responds to client requests with falsified IP configuration parameters, such as pointing the client to a malicious default gateway or fake DNS server. Explain what specific characteristics of the default DHCP protocol make this attack possible. [7.5 marks]  

**CLO #2: Demonstrate the basics of network concepts using state-of-the-art network tools.**  

**Q2:** Consider the scenarios below and answer the questions:  
a) Sara wants to send an email to her friend but is afraid that her router’s IP address might get leaked from her email address. Discuss whether this possibility exists and if so, then how? [10 marks]  
b) A military intelligence agency uses a secure, non-persistent HTTP connection for authentication. Explain whether any transmitted data is affected if the underlying TCP connection is not closed gracefully with a FIN handshake. [10 marks]  

**CLO #3: Demonstrate operations of various classical routing and switching protocol via simulators.**  

**Q3:** Consider the scenario below:  
Mr. Tufail at FAST university’s IT department calculates that the organization’s average internet usage is around 200 Mbps which results in users facing long delays and in some cases connectivity entirely drops.  
Answer the following question:  
Calculate the approximate range of bandwidth that FAST is currently subscribed to and suggest the minimum bandwidth to which the university should upgrade in order to mitigate the aforementioned issue. [7.5 marks]  

**Q4:** Consider the scenario below:  
The enterprise network of FF-Steel connects to the following two upstream Internet Service Providers for connectivity:  

- PTCL: Primary high-speed fiber link (10 Gbps), connected via gateway R1.  
- Nayatel: Low-bandwidth metered backup link (500 Mbps), connected via gateway R2.  
FF-Steel owns the IP address block 58.65.153.0/22, which is internally divided into four subnets (58.65.153.0/24 through 58.65.156.0/24). The network administrator wants all inbound Internet traffic to use PTCL under normal conditions, using Nayatel strictly if the primary fiber link fails.  
To achieve this, the IT administrator configures:  

- R1 (to PTCL) to advertise 58.65.153.0/22 with AS-PATH: [FF-Steel].  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

- R2 (to Nayatel with multiple gateways) to advertise 58.65.153.0/22 using AS-PATH Prepending: AS-PATH: [FF-Steel, FF-Steel, FF-Steel]. Since all other policy attributes are equal, prepending makes a route look longer.

**Answer the following questions:**

a) After applying this configuration, the administrator notices that some of the inbound Internet traffic is still arriving over the slow backup link from Nayatel. Assuming Nayatel is a commercial transit provider and FF-Steel is its paying customer, explain why AS-PATH prepending failed to stop Nayatel's customers from routing through it to reach FF-Steel. Demonstrate how an internal router’s forwarding table would be constructed in the latter when trying to reach FF-Steel. [10 marks]

b) To fix the issue in (a), Morty (a junior engineer) decides to split the advertisement on R1 (PTCL) so that R1 advertises both the summary 58.65.153.0/22 and a more specific prefix 58.65.155.0/24 (which hosts the company’s public web servers), while R2 (Nayatel) continues advertising only 58.65.153.0/22. How does this change immediately shift all inbound web server traffic (58.65.155.0/24) onto PTCL, even for networks directly connected to Nayatel? [5 marks]

c) Rick has a printer in his lab at FF-Steel to which an IP address of 192.168.1.9 is assigned so that he can send print jobs remotely from any device in his office. One day he sends a print job to the same printer from his home using his work laptop. Since Rick is already using the same device, which has the lab printer set as default, do you think he will be able to access it? In either case, give reason for your answer. [10 marks]

d) The Great Firewall (GFW) relies on a combination of policy and network infrastructure to restrict internet traffic entering and leaving China. Explain how the Exterior Gateway Protocols (EGP) enable a state-level network to control international traffic flows and restrict reachability to foreign IP prefixes. [5 marks]

**Q5:** In a Cyclic Redundancy Check (CRC) system, the sender performs modulo-2 division of the padded data frame $D \cdot 2^r$ by a standard generator polynomial $G$, yielding a quotient $n$ and a remainder $R$ such that:

$$
(D \cdot 2^r) \oplus R = n \cdot G
$$

Professor Dumbledor proposes an alternative verification scheme: instead of transmitting the data payload $D$ along with the remainder $R$, the sender transmits $D$ along with the quotient $n$. The receiver would then multiply $n$ by $G$ and verify if:

$$
(D \cdot 2^r) \oplus R = n \cdot G
$$

Evaluate this proposed scheme by comparing it with the standard CRC approach and explain whether transmitting $n$ is functionally relevant for the receiver. [10 marks]

**CLO #4: Apply Socket Programming (client/server) to solve various real-world problems, including ensuring of data integrity.**

**Q6:** Write Python pseudocode to implement a simplified Dynamic Host Configuration Protocol (DHCP) server and client that simulates IP address allocation process. Your code must also check whether an incoming client is explicitly requesting a previously assigned IP address and only grant the request if the latter is not currently leased out. For the sake of this exercise, you do not need to use raw sockets or configure network interfaces. Assume the client already has a temporary IP/port solely to exchange application-level DHCP messages. [25 marks]

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

[Marks: 5]  

**Question 3:**  
Trace the following program and complete the given Table 1.  

```text
[org 0x0100]
mov al, 0xB6
mov bl, 0x4F
shl bl, 1
and al, bl
or al, 0x08
xor al, 0xF0
not al
and al, 0x7F
test al, 0x0F
mov ax, 0x4c00
int 0x21
```

| Instruction       | Binary result in destination Register | Hex Value | ZF |
|-------------------|--------------------------------------|-----------|----|
| shl bl, 1         |                                      |           |    |
| and al, bl        |                                      |           |    |
| or al, 0x08       |                                      |           |    |
| xor al, 0xF0      |                                      |           |    |
| not al            |                                      |           |    |
| and al, 0x7F      |                                      |           |    |
| test al, 0x0F     |                                      |           |    |

Table 1  

**Question 4:**  

[Marks: 10]  

A computer network uses an 8088 microprocessor to encrypt an 8-bit data packet before transmission. The sender receives the data 5AH and uses an encryption key 3CH to encrypt it using XOR. Before transmission, the sender must set Bit 7 to indicate that the packet is encrypted and clear Bit 0 to indicate that the packet is ready for transmission. At the receiving end, the receiver first checks Bit 7 using the TEST instruction. If the packet is encrypted, it clears Bit 7, decrypts the data using the same XOR key, and finally uses the NOT instruction to generate the complemented version of the original data.  

Develop an 8088 Assembly Language program to perform all the above operations.  

**Important Instructions:** You have to strictly organize your answer sheet as given below. Marks will be deducted if these instructions are not followed. The remaining pages may be used for the rough work.  

---

Question 1: Page 2 & 3 of your answer sheet  

Question 2: Page 4 & 5 of your answer sheet  

Question 3: Page 6 of your answer sheet  

Question 4: Page 7 of your answer sheet  

Fall 2026  
Department of CS/SE/AI
