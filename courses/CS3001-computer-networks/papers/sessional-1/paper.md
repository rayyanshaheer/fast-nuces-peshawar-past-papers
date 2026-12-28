# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** Fall-2017  
**Time Allowed:** 1 hour  
**Course:** Computer Networks  

**Examination:** Sessional-I  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 19-9-2017  
**Instructor Name:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1. (a) Differentiate between  
[6]  

a. Data and Signal.  

b. Simplex and Full Duplex mode of communication.  

c. Point to Point and Multi Point Communication Link.  

d. Star and Bus Topology.  

e. MAN and PAN.  

f. De Facto and De Jure Standards.  

(b) Discuss the main features of Client Server and Peer to Peer Networks.  
[4]  

---

## Q2. (a) Explain the use of OSI model with the help of proper example and write down the name of layers mentioned in the model.  
[3]  

(b) Distinguish between the terms process to process delivery, source to destination delivery, node to node delivery and explain how these terms are interlinked with each other.  
[4]  

(c) Discuss the role of the following addresses in networking.  
[3]  

a. Port Number.  

b. IP Address.  

c. MAC Address.  

---

## Q3. Discuss the role of following devices in networking.  
[10]  

a. Switches.  

b. Routers.  

c. Firewall.  

d. Proxy Server.  

e. Bridges.

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** Spring 2018  
**Time Allowed:** 1:00 hour  
**Course:** Computer Programming  

**Examination:** Sessional I  
**Total Marks:** 30 **Weightage:** 15  
**Date:** 19-2-2018  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1

**(A)** Make a program to calculate the sum of first 10 even numbers using a recursion.  
[5]

**(B)** Write a program that will make 2 dimensional array of size 4 x 3. This array will be passed as an argument to a function named “Average” that will calculate the average of the values present at every row of the array and will return it to the called function.  
[5]

---

## Q2

**(A)** What will be the output of the following code. “strncmp()” compares two strings up to the length given as 3rd argument and returns zero if it matches otherwise returns 1 and “strlen()” returns length of the string.  
[5]

```cpp
int myStrStr(char * str, char * sub) {
    int flag = 0;
    int i=0, len1=0, len2=0;
    len1 = strlen(str);
    len2 = strlen(sub);
    while(str[i] != '\0'){
        if(str[i] == sub[0]){
            if((i+len2)>len1)
                break;

            if(strncmp(str+i, sub, len2)==0){
                flag = 1;
                break;
            }
        }
        i++;
    }

    return flag;
}
```

**(B)** Make a class “Student” whose object can store name of a student (String), roll number (int) and marks percentage (float). Analyze the problem and include the constructors for each and every case of data initialization (which is feasible) in the implementation.  
[5]

---

## Q3

**(A)** Make a class Sorter containing a function named “Bubble_Sort”, which will sort an array of structure named “Customer”. “Customer” object will contain Name of a customer, Customer Id and Business value of the customer. This array will be passed as an argument to the object and object will return the sorted array in ascending order on the basis of business value of the customer.  
[10]

---

Paper Name

<!-- page 3 -->

**National University**  
of Computer & Emerging Sciences Peshawar Campus  

---

**Program:** BSCS (Section A & B)  
**Semester:** Fall 2019  
**Time Allowed:** 1:00 hour  
**Course:** Computer Networks  

**Examination:** SESSIONAL - 1  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 23rd September, 2019  
**Instructor:** Dr. Usman Habib  

---

**NOTE:** Attempt all questions. The [ ] represents the marks for each question

---

### 1. This question contains multiple parts:

**a.** Router, switches and repeaters work on different layers of OSI model. Is there any possibility where three of them work on same layer? [2]

**b.** The error and flow control are formed on both Transport and Data link layers of OSI model. Elaborate why the same task is performed on both layers? [2]

**c.** List the different layers of the OSI layered architecture, their operations, and their functions briefly. [4]

**d.** Argue the need of different level of addresses used in the OSI layer? [2]

**e.** What is the draw back if we increase the levels of signal? [2]

**f.** Draw the signal elements for each data element while using Manchester and differential Manchester method? Also discuss the different properties for each case [3]  
  i. 00010101  
  ii. 00110011

---

### 2. Find the total delay (latency) for a frame of size 5 million (5000,000) bits that is being sent on a link with 10 routers each having a queuing time of 2 μs and a processing time of 1 μs. The length of the link is 2000 Km. The speed of light inside the link is 2 × 10⁸ m/s. The link has a bandwidth of 5 Mbps. Which component of the total delay is dominant? Which one is negligible? [5]

---

### 3. The figure given below shows a small scale network comprising one switch, one router and six personal computers. For this network, consider data being sent from the personal computer (A) to personal computer (F). Indicate the values of the source and destination address fields of the frame and the IP header for each transition. [10]

**For Example At Computer A**  
  Source IP: 192.168.1.001  
  Source MAC: 11-11-11-11-11-11  
  Destination IP: 192.168.3.002  
  Destination MAC: 00-00-00-00-00-00  


![Network diagram showing computers A, B, C, D, E, F, Switch S1, Router R1, with IP and MAC addresses labeled on each device and connections](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[ A ] -- 192.168.1.001 / 11-11-11-11-11-11 --> S1
    B[ B ] -- 192.168.1.002 / 22-22-22-22-22-22 --> S1
    C[ C ] -- 192.168.2.001 / 33-33-33-33-33-33 --> S1
    D[ D ] -- 192.168.2.003 / 44-44-44-44-44-44 --> S1
    E[ E ] -- 192.168.3.001 / 55-55-55-55-55-55 --> R1
    F[ F ] -- 192.168.3.002 / 66-66-66-66-66-66 --> R1

    S1[ Switch S1 ] -- 192.168.1.000 / 00-00-00-00-00-00 --> R1
    S1 -- 192.168.2.000 / 33-33-33-33-33-33 --> R1
    R1[ R1 ] -- 192.168.2.002 / 44-44-44-44-44-44 --> S1
    R1 -- 192.168.3.000 / 77-77-77-77-77-77 --> E & F

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#f9f,stroke:#333,stroke-width:2px
    style D fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#f9f,stroke:#333,stroke-width:2px
    style F fill:#f9f,stroke:#333,stroke-width:2px
    style S1 fill:#f9f,stroke:#333,stroke-width:2px
    style R1 fill:#f9f,stroke:#333,stroke-width:2px
```

- The diagram shows a network topology with devices A–F, Switch S1, and Router R1.
- Each device has an IP address and MAC address labeled.
- Switch S1 connects devices A, B, C, D and links to Router R1 via two interfaces (192.168.1.000 and 192.168.2.000).
- Router R1 connects to Switch S1 and devices E and F via interfaces 192.168.2.002 and 192.168.3.000.
- Arrows indicate data flow direction (e.g., from A to S1, then to R1, then to E/F).
- The top text indicates a packet from Source IP 192.168.1.001 (MAC 11-11-11-11-11-11) to Destination IP 192.168.3.002 (MAC 00-00-00-00-00-00).

</details>
