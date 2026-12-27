# legacy-unsorted

Q5. This question has multiple parts.

a. What will be the 16 bit checksum to be sent for the following message? Consider 16 bit size of each word [5 marks]

First word = 466F  
Second word = 726F  
Third word = 757A  
Fourth word = 616E  

b. What will be the code word for the following data word $x^9 + x^2 + 1$? The $x^4 + x$ can be used as generator and 3 redundant bits [5 marks]

Q6. There are various types of algorithm used for flow control. Discuss the Go back N algorithm for flow control and discuss how it is better than other algorithms? [7 marks]

Q7. This question has multiple parts

a. What is flooding? Also discuss the problems associated with it. [2 marks]

b. Consider the network given on the right comprising of devices A, B, C, D, E, F. Device A in the network needs to send a packet/message to device E. Determine the path to be followed using Link-State Routing showing each step. [5 marks]


![Network diagram with nodes A, B, C, D, E, F and weighted edges](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[A] -- 2 --> B[B]
    A -- 5 --> D[D]
    B -- 2 --> C[C]
    D -- 2 --> C
    C -- 3 --> F[F]
    E[E] -- 3 --> F
```

- Nodes A, B, D, E, F, C are represented as circular nodes with labels.
- All edges are undirected and weighted with the given numbers (2, 5, 3).
- The diagram is an undirected weighted graph with 6 nodes and 6 edges.

</details>


Q8. Describe how remote logging service works at application layer. How the different character sets at client and server are managed? [5 marks]

Q9. This Question has multiple parts

a. Briefly describe the traffic shaping methods used for congestion control? [3 marks]

b. This question is to handle congestion control, and changes in the advertised congestion window (CWND). Draw a graph for managing congestion in a network with the following details? [7 marks]  
(Use page 3 for drawing the graph. Remove page 3 only and attach it to your answer sheet)

- Threshold value = 16  
- 3 Acks at round 2  
- Time out at round 8  
- Time out at round 10  
- 3 Acks at round 14  

The End

Computer Networks

<!-- page 2 -->

**Question #2:** Consider the same subnetting scenario of Figure 1 and class C address of 204.15.5.0/24, if we want to use Variable Length Subnet Masking (VLSM), in order to minimize the address space wastage:

Answer the following questions (consider the same figure 1 and VLSM)  
[20]

i. Calculate the subnet mask for each sub-network  
ii. Write the range of usable host addresses in each case.  
iii. Write broadcast and network address for each network.  
iv. What will be the new subnet mask for each network?  
v. Write the first usable host address and the last usable host address for each network.  
vi. What will be the ratio of usable host addresses to the unusable host address for the whole subnetting scheme?  
vii. Which network(s) have the most wasted addresses? Mention the names along with count.  
viii. Make/Draw the chart of wasted address space and used address space in a single chart mentioning the space for all the sub networks.

---

**Routing Protocols and Static/Default Route Configurations.**  
[10+10]

**Q-3 :** Provide short answers to the following questions (3 lines maximum)  
[10]

i. What is the difference between static route and default route?  
ii. Why we use static and default route?  
iii. Are they manually configured or through routing protocols?  
iv. What is an administrative distance? Write the administrative distances of static route, RIP, OSPF and EIGRP.  
v. Write the commands to configure the static and default route on a router R (General from only).

---

**Q-4.** Consider the following Scenario of Figure 2. Configure R1, R2 and R3 by enabling EIGRP on all routers and also configure default static route where necessary. Routing tables on R1, R2 and R3 must have default static route included/exchanged through routing updates (R2 and R3 only).  
[10]


![LAN connected to ISP Network with routers R1, R2, R3, switches S1, S2, S3, PCs PC1, PC2, PC3, Internet, Web Server, and IP addresses 192.168.1.0/24, 192.168.2.0/24, 192.168.3.0/24, 192.168.4.0/24, 192.168.5.0/24, 202.90.30.50/30, 64.100.0.10](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    PC1 --> S1
    S1 --> R1
    R1 --> R2
    R2 --> S2
    S2 --> PC2
    R2 --> R3
    R3 --> S3
    S3 --> PC3
    R1 -->|202.90.30.50/30| Internet
    Internet --> WebServer

    subgraph LAN1
        PC1
        S1
    end

    subgraph LAN2
        R1
        R2
    end

    subgraph LAN3
        S2
        PC2
    end

    subgraph LAN4
        R2
        R3
    end

    subgraph LAN5
        S3
        PC3
    end

    subgraph InternetCloud
        Internet
        WebServer
    end

    style PC1 fill:#f9f,stroke:#333,stroke-width:2px
    style S1 fill:#f9f,stroke:#333,stroke-width:2px
    style R1 fill:#f9f,stroke:#333,stroke-width:2px
    style R2 fill:#f9f,stroke:#333,stroke-width:2px
    style S2 fill:#f9f,stroke:#333,stroke-width:2px
    style PC2 fill:#f9f,stroke:#333,stroke-width:2px
    style R3 fill:#f9f,stroke:#333,stroke-width:2px
    style S3 fill:#f9f,stroke:#333,stroke-width:2px
    style PC3 fill:#f9f,stroke:#333,stroke-width:2px
    style Internet fill:#f9f,stroke:#333,stroke-width:2px
    style WebServer fill:#f9f,stroke:#333,stroke-width:2px

    linkStyle default stroke:#333,stroke-width:2px
```

- **Network Segments**:  
  - 192.168.1.0/24: PC1 → S1 → R1  
  - 192.168.2.0/24: R1 → R2  
  - 192.168.3.0/24: R2 → S2 → PC2  
  - 192.168.4.0/24: R2 → R3  
  - 192.168.5.0/24: R3 → S3 → PC3  
  - 202.90.30.50/30: R1 → Internet  
  - Web Server: 64.100.0.10 (connected via Internet)

- **Devices**:  
  - R1, R2, R3: Routers  
  - S1, S2, S3: Switches  
  - PC1, PC2, PC3: End hosts  
  - Internet: Cloud symbol  
  - Web Server: Server icon

- **Connections**: All links are point-to-point except for switch-to-PC connections which are local LAN segments.

</details>


**Figure 2: LAN connected to ISP Network**

Your answer should include all the commands required for enabling EIGRP on R1, R2 and R3 along with static/default route where necessary.

---

Good Luck!  
;)  
25 . 224  
224  
246  
240  
252

2 | 2

<!-- page 3 -->

Q6. This question has multiple parts  

a. Discuss and differentiate between the Go back N ARQ and Selective Repeat Request protocols for flow and error control? [8 marks]  

b. Derive the formula for link utilization (U) for the stop-and-wait protocol. You may assume that a sender always has packets to send and that packets are never lost or in error. If other assumptions are needed to complete a reasonable derivation, state them. (In the figure t_pr represents propagation time; t_fr represents time for frame transmission; t_proc for processing and t_ack is the time for acknowledgement packet) [4 marks]  


![Timing diagram showing data and ack transmission with labeled delays: t_pr, t_fr, t_proc, t_ack](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Data Transmission] -->|t_pr| B[Data]
    B -->|t_fr| C[Data + Acknowledgement]
    C -->|t_proc| D[Acknowledgement]
    D -->|t_pr| E[Ack]
    E -->|t_proc| F[End]
```

- The diagram represents a timing sequence for data and acknowledgment transmission.
- `t_pr` denotes propagation delay, `t_fr` is frame transmission time, and `t_proc` is processing delay.
- The shaded regions indicate active transmission periods for data and ack signals.

</details>


Q7. This question has multiple parts  

a. Differentiate between pure Aloha and slotted Aloha? [3 marks]  

b. Create a code for 8 systems using Code Division multiple Access. What will be the data on the channel if with the following [7 marks]  

System 1: 0  
System 2: Silence  
System 3: 1  
System 4: Silence  
System 5: 0  
System 6: Silence  
System 7: 1  
System 8: 0  

Q8. Find the addresses for the following network having address 192.168.1.126. The network has the further four subnets having 32, 16 and 16 systems. Give the following information for each subnet: [6 marks]  
Subnet Addresses:  
Host Addresses:  
Also give the following information  
Network address:  
Broadcast Address:  
Mask:  

Q9. This question has multiple parts  

a. What is flooding? Also discuss the problems associated with it. [3 marks]  

b. How does link state routing work? Discuss briefly. [5 marks]  

c. Consider the network given on the right comprising of devices A, B, C, D, E, F. Device A in the network needs to send a packet/message to device G. Determine the path to be followed using Link-State Routing. [7 marks]  

Computer Networks

<!-- page 4 -->

Computer Networks



![Network topology diagram with nodes A, B, C, D, E, F and links labeled with weights (A-B: 2, A-D: 5, B-E: 1, B-C: 2, C-D: 2, C-F: 3, E-F: 3), alongside a congestion window (CWND) vs. Time graph with labeled points A, B, C, D, E, F, G](assets/fig_p04_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A -->|2| B
    A -->|5| D
    B -->|1| E
    B -->|2| C
    C -->|2| D
    C -->|3| F
    E -->|3| F
```

- The graph represents a network topology with 6 nodes (A, B, C, D, E, F) and weighted undirected links.
- The weights on the edges represent link costs or distances.
- Adjacent to the graph is a congestion window (CWND) vs. time plot with labeled points A, B, C, D, E, F, G, showing phases of TCP congestion control (e.g., slow start, congestion avoidance, fast recovery, etc.).

</details>


Q10. The figure below illustrates, for a single TCP connection, changes in the advertised congestion window (CWND). [6 marks]

(i) Indicate which phase of congestion control the TCP connection is in at A.

(ii) Indicate which phase of congestion control the TCP connection is in at G.

(iii) Indicate which phase of congestion control the TCP connection is in at E.

(iv) Describe the event that has occurred at D.

(v) Describe the event that has occurred at F.

Q11. Describe the function of DNS and its connection to namespaces? [6 marks]

THE END
