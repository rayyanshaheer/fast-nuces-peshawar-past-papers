# 2019-final

# National University of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS (Section A & B)  
**Semester:** FALL – 2019  
**Time Allowed:** 3:00 hour  
**Course:** Computer Networks  

**Examination:** FINAL  
**Total Marks:** 100  
**Weightage:** 50  
**Date:** 16th December, 2019.  
**Instructor:** Dr. Usman Habib.

---

**NOTE:** Attempt all questions.

---

## Q1. Answer the following questions briefly. Each part contains 2 marks except part g [17 marks]

a. Briefly describe circuit switching and packet switching?  

b. Compare and contrast flow control and error control.  

c. Show the packet flows for TCP connection establishment and termination?  

d. In link state routing how the infinite loop of link state messages is stopped?  

e. What determines the sender window size in TCP?  

f. What is traffic shaping? Name two methods to shape traffic.  

g. How are control and data characters distinguished in NVT character set?  

h. Encode the following digital data using Manchester and differential Manchester methods. [3 marks]  
  i. 10110011  
  ii. 11101010  

---

## Q2. This question has multiple parts

a. What are the benefits of spreading a signal? Discuss the Frequency Hopping Spread Spectrum technique. [5 marks]  

b. Ten sources, six with a bit rate of 200 kbps and four with a bit rate of 400 kbps are to be combined using multilevel TDM with no synchronizing bits. Answer the following questions about the final stage of the multiplexing: [8 marks]  
  i. What is the size of a frame in bits?  
  ii. What is the frame rate?  
  iii. What is the duration of a frame?  
  iv. What is the data rate?  

---

## Q3. This question has multiple parts [10 marks]

a. What will be the code word for the following data word $x^7 + x^2 + 1$. The $x^3 + 1$ can be used as generator  

b. What is the value of the checksum? A sender has two data items to send: 4567 and BA98.  

---

## Q4. This question has multiple parts

a. Discuss and differentiate between the Go back N ARQ and Selective Repeat Request protocols for flow and error control? [7 marks]  

b. Using 5-bit sequence numbers, what is the maximum size of the send and receive windows for each of the following protocols? [6 marks]  
  i. Stop-and-Wait ARQ  
  ii. Go-Back-N ARQ  
  iii. Selective-Repeat ARQ  

---

## Q5. This question has multiple parts: [12 marks]

a. What is an advantage of a hierarchical name space over a flat name space for a system the size of the Internet? [5 marks]  

---

Computer Networks

<!-- page 2 -->

b. Derive the formula for link utilization (U) for the stop-and-wait protocol (i.e. the useful time / (useful time + overhead ) ). You may assume that a sender always has packets to send and that packets are never lost or in error. If other assumptions are needed to complete a reasonable derivation, state them. (In the figure t_pr represents propagation time; t_fr represents time for frame transmission; t_proc for processing and t_ack is the time for acknowledgement packet) [7 marks]


![Diagram showing data, ack, t_pr, t_fr, t_proc, t_ack](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Data] -->|t_pr| B
    B -->|t_fr| C
    C -->|t_proc| D
    D -->|t_ack| E
    E -->|t_pr| F
    F -->|t_fr| G
    G -->|t_proc| H
    H -->|t_ack| I
    I -->|t_pr| J
    J -->|t_fr| K
    K -->|t_proc| L
    L -->|t_ack| M
```

- The diagram shows a sequence of data transmission and acknowledgment (ack) with associated time intervals: `t_pr` (propagation), `t_fr` (frame), `t_proc` (processing), and `t_ack` (acknowledgment).
- The shaded regions represent the data and ack packets, with the `data` packet being wider and the `ack` packet narrower, indicating different durations or sizes.
- The dashed lines indicate the boundaries of the time intervals for each phase.

</details>


Q6. This question has multiple parts  

a. Compare and contrast a random access protocol with a channelizing protocol? [3 marks]  

b. Create a code for 8 systems using Code Division multiple Access. What will be the data on the channel if with the following [7 marks]  
System 1: 0  System 2: Silence  System 3: 0  System 4: Silence  
System 5: 1  System 6: Silence  System 7: 1  System 8: 0  

Q7. Find the addresses for the following network having address 192.168.1.125. The network has the further four subnets having 32, 16 and 16 systems. Give the following information for each subnet: [8 marks]  
Subnet Address:  
Host Addresses:  
Also give the following information  
Network address:  
Broadcast Address:  
Mask:  

Q8. This question has multiple parts  

a. What is sync flooding attack? Also discuss the problems associated with it and solution that has been given in SCTP. [4 marks]  

b. Consider the network given on the right comprising of devices A, B, C, D, E, F. Device A in the network needs to send a packet/message to device F. Determine the path to be followed using Link-State Routing. [6 marks]  


![Network diagram with nodes A, B, C, D, E, F and edge weights: A-B:2, B-E:1, B-C:2, A-D:5, C-D:2, C-F:3, E-F:3](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A---|2|B
    B---|1|E
    B---|2|C
    A---|5|D
    D---|2|C
    C---|3|F
    E---|3|F
```

- Nodes A, B, C, D, E, F are represented as circles with labels.
- Edge weights are shown as numbers on the connecting lines.
- Nodes B and D are shaded differently from others, indicating possible visual distinction (e.g., selected or special status).

</details>


Q9. This question is to handle congestion control, and changes in the advertised congestion window (CWND). Draw a graph for managing congestion in a network with the following details? [7 marks]  
threshold = 2  
3 Ack = 5 round  
time out = 8 round  
3 Ack = 16 round  

Computer Networks
