# 2025-fall-final

# National University of Computer and Emerging Sciences
Peshawar Campus

## Computer Networks (CS3001)
**Date:** Tuesday 16th December 2025  
**Course Instructor(s):** Dr. Bilal Khan  
**Final Exam**  
**Total Time (Hrs):** 3  
**Total Marks:** 80  
**Total Questions:** 8  
**Semester:** Fall 2025  

**None** **None**  
Student Signature  

---


Attempt all the questions.

---

## CLO 1: Explain the basic concepts of TCP/IP layers and the functionalities of each layer.

### Question 1:  
[5x2 = 10 marks]  
Give brief but concise answers to the following questions:

(i) What is one main functional difference between http and smtp?

(ii) What is the main operational difference between POP3 and IMAP protocols? What ports do they use?

(iii) According to DNS resolution, which type of query (iterative or recursive) places more burden on the contacted name server?

(iv) Name two services that are provided by both the transport layer AND the link layer.

(v) To receive the hostname of the authoritative name server, what value should be mentioned in the 'type' field of the DNS query?

---

## CLO 2: Describe the current architecture of the Internet and the entities involved in it.

### Question 2:  
Suppose two satellite phones A and B are communicating with each other using Geostationary Satellite located at a distance of 35,786Km from earth. The satellite relays segments sent from A to B. Both links have a bandwidth of 50kbps and do not lose or corrupt segments. Phone A sends segments of size 1000 bits using rdt2.2 and upon reception are acknowledged by receiver immediately with acknowledgement having negligible size. Answer the following questions:

(a) What is phone A utilization? [2.5 marks]

(b) What is the throughput of the network? [2.5 marks]

(c) Now assume that phones A and B are communicating using GBN protocol instead of rdt2.2 and all other parameters remain the same. Phone A has infinite amount of data to send. Assume that network does not lose or corrupt segments, then what window size should phone A use to achieve maximum network performance. [5 marks]

---

## CLO 3: Apply the measurement attributes involved basic network performance analysis.

### Question 3 (new):  
[10 marks]  
Consider two network entities, A and B, which are connected by a perfect bidirectional channel that does not corrupt, lose, or reorder packets. The two entities must deliver data messages to each other in strict alternation: first A sends a message to B, then B sends a message to A, then A sends again to B, and so on. If an entity is in a state where it should not send, and the upper layer attempts to pass data down for transmission to the other side, that request must be rejected by issuing

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

send_reject(data) to inform the higher layer that transmission is currently not possible. Your task is to design a Finite State Machine (FSM) specification for this protocol. Provide one FSM for entity A and another for entity B. The FSMs should together enforce the required strict alternation of sending. Clearly indicate the initial state of each FSM. Use only the minimal set of actions and events needed to achieve the alternating behavior; do not introduce unnecessary functionality. Focus on capturing the synchronized, turn-based interaction between A and B.

✔ CLO 4: Understand how basic networking protocols can be used to assist in network design and implementation.

---

**Question 4:**  
[10 marks]

A company has a small enterprise network with three hosts (H1, H2 and H3) connected to a company router. The router connects the company’s LAN to the ISP’s WAN. The ISP assigns the company router’s WAN-side interface the IP address: 24.34.112.235. The company’s internal network uses the private address block: 192.168.1.0/24. All three hosts have two ongoing TCP connections each to the remote email server at 128.119.40.86. Please solve the below parts:

✔ (a) Draw diagram for the above mentioned network and assign IP addresses to all interfaces in the network (router interfaces and host interfaces). [2 marks]  
✔ (b) For all the TCP connections, provide the corresponding entries in the NAT translation table on the company router. [8 marks]

---

**Question 5:**  
[10 marks]

The Figure given below plots the evolution of TCP’s congestion window at the beginning of each RTT. In this figure, TCP sends the number of segments equal to the size of the congestion window at the beginning of each time unit. This results in one of the phases of the TCP congestion control mechanism.


![Graph of CongWin (segments) vs Transmission Round (TR), showing sawtooth pattern with increases and drops at specific RTTs](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

- X-axis: Transmission Round (TR), labeled from 1 to 35 with ticks at odd numbers (1, 3, 5, ..., 35)
- Y-axis: CongWin, segments, labeled from 0 to 20 in increments of 2
- Data points (CongWin, TR) as diamond markers connected by line segments:
  - (1, 1) → (2, 3) → (4, 5) → (8, 7) → (16, 9) → (20, 9) → (1, 11) → (2, 13) → (4, 15) → (8, 17) → (16, 19) → (1, 21) → (2, 23) → (4, 25) → (8, 27) → (1, 29) → (2, 31) → (4, 33) → (8, 35)
- The graph shows a sawtooth pattern: exponential increase (slow start or congestion avoidance) followed by a sharp drop (congestion event) at TR=11, TR=21, TR=29.
- The first peak reaches 20 segments at TR=9, then drops to 1 at TR=11.
- Second peak reaches 16 segments at TR=19, then drops to 1 at TR=21.
- Third peak reaches 14 segments at TR=27, then drops to 1 at TR=29.
- Fourth peak reaches 12 segments at TR=35.
- All drops occur at odd TR values (11, 21, 29) and reset CongWin to 1.
- The graph is labeled "CongWin, segments" on Y-axis and "Transmission Round (TR)" on X-axis.

</details>


Your task is to list down **all** the intervals (by mentioning the starting and ending RTT) during which TCP was in one of the phases in the reference table given below.

| Time Interval [start-- end] | Phase of the TCP Congestion Control |
| --------------------------- | ----------------------------------- |

---

Fall 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Question 6:**  
Consider a router that interconnects three subnets: Subnet 1, Subnet 2, and Subnet 3. Suppose all of the interfaces in each of these three subnets are required to have the prefix 223.1.17/24. Also suppose that Subnet 1 is required to support at least 60 interfaces, Subnet 2 is to support at least 90 interfaces, and Subnet 3 is to support at least 12 interfaces.

**(a)** Provide three network addresses of the form a.b.c.d/x that satisfy these constraints. [10 marks]  

**(b)** Suppose the subnets 1, 2, 3 are connected with the router’s interface 0, interface 1, interface 2, respectively. Then also provide the forwarding tables (using the longest prefix matching) for each interface in the binary string notation. [5 marks]  

---

**Question 7:** Consider the network shown below. Suppose AS3 and AS2 are running OSPF for their intra-AS routing protocol. Suppose AS1 and AS4 are running RIP for their intra-AS routing protocol. Suppose eBGP and iBGP are used for the inter-AS routing protocol. Initially, suppose there is no physical link between AS2 and AS4.

**I.** Router 3a learns about x from which routing protocol? [1 mark]  
**II.** Router 1c learns about x from which routing protocol? [1 mark]  

Once router 1d learns about x it will put an entry (x, I) in its forwarding table.  

**III.** Will I be equal to I1 or I2 for this entry? Explain why in one sentence. [1 mark]  
**IV.** Now suppose that there is a physical link between AS2 and AS4, shown by the dotted line. Suppose router 1d learns that x is accessible via AS2 as well as via AS3. Will I be set to I1 or I2? Explain why in one sentence. [1 mark]  
**V.** Now suppose there is another AS, called AS5, which lies on the path between AS2 and AS4 (not shown in diagram). Suppose router 1d learns that x is accessible via AS2 AS5 AS4 as well as via AS3 AS4. Will I be set to I1 or I2? Explain why in one sentence. [1 mark]  


![Network diagram showing AS1, AS2, AS3, AS4 with routers labeled 1a, 1b, 1c, 1d, 2a, 2b, 2c, 3a, 3b, 3c, 4a, 4b, 4c, and a destination x connected to 4a. AS1 uses RIP, AS2 and AS3 use OSPF, AS4 uses RIP. Dotted line connects AS2 and AS4. Router 1d has interfaces I1 and I2.](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph AS1 [AS1]
        1a
        1b
        1c
        1d
        1a -- 1b
        1a -- 1c
        1b -- 1d
        1c -- 1d
        1d -- I1
        1d -- I2
    end
    subgraph AS2 [AS2]
        2a
        2b
        2c
        2a -- 2b
        2b -- 2c
        2c -- 2a
    end
    subgraph AS3 [AS3]
        3a
        3b
        3c
        3a -- 3b
        3b -- 3c
        3c -- 3a
    end
    subgraph AS4 [AS4]
        4a
        4b
        4c
        4a -- 4b
        4b -- 4c
        4c -- 4a
        4a -- x
    end
    1a -- 3a
    1b -- 2a
    1c -- 4c
    2c -- 4a
    3a -- 4c
    4a -- x
    style AS1 fill:#f9f,stroke:#333,stroke-width:2px
    style AS2 fill:#f9f,stroke:#333,stroke-width:2px
    style AS3 fill:#f9f,stroke:#333,stroke-width:2px
    style AS4 fill:#f9f,stroke:#333,stroke-width:2px
    style 1a fill:#f9f,stroke:#333,stroke-width:2px
    style 1b fill:#f9f,stroke:#333,stroke-width:2px
    style 1c fill:#f9f,stroke:#333,stroke-width:2px
    style 1d fill:#f9f,stroke:#333,stroke-width:2px
    style 2a fill:#f9f,stroke:#333,stroke-width:2px
    style 2b fill:#f9f,stroke:#333,stroke-width:2px
    style 2c fill:#f9f,stroke:#333,stroke-width:2px
    style 3a fill:#f9f,stroke:#333,stroke-width:2px
    style 3b fill:#f9f,stroke:#333,stroke-width:2px
    style 3c fill:#f9f,stroke:#333,stroke-width:2px
    style 4a fill:#f9f,stroke:#333,stroke-width:2px
    style 4b fill:#f9f,stroke:#333,stroke-width:2px
    style 4c fill:#f9f,stroke:#333,stroke-width:2px
    style x fill:#f9f,stroke:#333,stroke-width:2px
```

- AS1 uses RIP, AS2 and AS3 use OSPF, AS4 uses RIP as labeled.
- Dotted line connects 2c (AS2) to 4a (AS4), indicating an inter-AS link.
- Router 1d in AS1 has two interfaces labeled I1 and I2.

</details>
  

---

**Question 8:** Suppose two Ethernet users are using CRC as error detection mechanism. Now given the data word 1010011110 and the generator 10111  

**a)** Show the generation of the codeword at the sender side using binary division. [5 marks]  
**b)** Show the checking of the codeword at the receiver side assuming no error has occurred. [5 marks]  

---

Fall 2025  
Department of Computer Science
