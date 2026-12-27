# 2016-sessional-1-dr-usman-habib

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS14 (Section A & B)  
**Semester:** Fall 2016  
**Time Allowed:** 1:00 hour  
**Course:** Computer Networks, (CS 307)  
**Examination:** SESSIONAL - I  
**Total Marks:** 50   **Weightage:** 15  
**Date:** 19th September, 2016  
**Instructor:** Dr. Usman Habib  

---

**NOTE:** Attempt all questions. The [ ] represents the marks for each question

---

**1.** List the different layers of the OSI layered architecture, their operations, and their functions briefly. [5]

**2.** What is the reason that a router will only have the lower three layers, while a computer system will have the entire protocol stack? [3]

**3.** Discuss the different level of addresses used in the OSI layer? [4]

**4.** Explain the following concepts briefly [10]  

  a. Simplex and half duplex mode of communication.  

  b. Point to point and multipoint connections.  

  c. Nyquist and Shannon’s theorem.  

  d. Star and ring topology.  

  e. De-jure and de-facto protocols.

**5.** In a mesh network if we have N systems and the cost for each network interface is M (Rs.). Calculate how many connections will be required for connecting all the systems in a mesh network. Also calculate the total cost for network interfaces for making the mesh network? [4]

**6.** Discuss the different delays in the network? [4]

**7.** What is the draw back if we increase the levels of signal? [4]

**8.** What is the difference between baseband and bandpass? [4]

**9.** Discuss the different causes of signal impairment (problem in signals)? [6]

**10.** Fill the spaces left empty for different addresses in the figure given below. One of the examples of addresses in the figure give below on the sender side A/10 represents IP/Mac addresses. [6]  
(The empty places for address are represented with numbers from 1 to 6 in bold letters.)


![Network diagram showing data flow through LANs, routers, and layers with labeled address fields 1 to 6](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Sender] -->|A/10| B[Upper layers]
    B --> C[Data]
    C --> D[Network layer]
    D --> E[AP Data]
    E --> F[Data link layer]
    F --> G[20 10 AP Data T2]
    G --> H[LAN 1]
    H --> I[Router 1]
    I --> J[20 10 AP Data T2]
    J --> K[LAN 2]
    K --> L[Router 2]
    L --> M[95 66 AP Data T2]
    M --> N[Receiver]
    N --> O[P/95]
    O --> P[Upper layers]
    P --> Q[Data]
    Q --> R[Network layer]
    R --> S[AP Data]
    S --> T[Data link layer]
    T --> U[95 66 AP Data T2]

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style O fill:#f9f,stroke:#333,stroke-width:2px
    style I fill:#f9f,stroke:#333,stroke-width:2px
    style L fill:#f9f,stroke:#333,stroke-width:2px

    subgraph LAN 1
        H
    end

    subgraph LAN 2
        K
    end

    subgraph LAN 3
        M
    end

    G -->|1.| H
    J -->|2.| I
    J -->|3.| I
    K -->|4.| L
    K -->|5.| L
    M -->|6.| N
```

- The diagram shows data encapsulation and forwarding through three LANs connected by two routers.
- Physical addresses (MAC addresses) are changed at each router interface (e.g., from 20 10 to 82 11 at Router 1, then to 95 66 at Router 2).
- The network layer header (AP Data) remains unchanged throughout the journey.
- The sender is labeled A/10, receiver P/95, and routers have interface labels (F/20, T/99, Z/66, N/33, X/44, V/55).

</details>


```text
A/10
Sender
Upper layers [Data]
A/P [Data] Network layer
1. [2010 A P Data T2]
Data link layer
LAN 1
2. [2010 A P Data T2]
To another network
F/20
Router 1
T/99
3. [A P Data]
4. [X A P Data T2]
Physical addresses changed
LAN 2
LAN 3
Data link layer
[9566 A P Data T2]
A/P [Data] Network layer
6. [Y A P Data T2]
A P [Data]
Upper layers [Data]
Physical addresses changed
Receiver
P/95
Router 2
Z/66
N/33
To another network
Y/55
5. [5A A P Data T2]
A P Data
```
