# 2017-fall-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CL307(A, B)  
**Semester:** FALL – 2017  
**Time Allowed:** 02:00 hour  
**Lab:** Computer Networks  
**Examination:** Final  
**Total Marks:** 60, **Weightage:** 40  
**Date:** 06/12/2017  
**Instructor:** Muhammad Siddique  

---

**NOTE:** Attempt all questions.

1. Show your calculations in binary and decimal for each step where necessary.  
2. Writing the answers without providing explicitly the required calculations will lead to zero weight-age.  
3. Provide the reason for a particular step where calculations are not applicable  

---

## SUBNETTING  
[20+20]

### Question #1: Consider the figure Subnetting Scenario 1, and class C address of 204.15.5.0/24:  
Subnetting the network according to the hosts mentioned for each sub-network:  

Answer the following questions  
[20]

i. How many IP addresses are wasted if we consider uniform length subnet masking?  
ii. Write the range of usable host addresses in each case.  
iii. Write broadcast and network address for each network.  
iv. What will be the new subnet mask for each network, in case of uniform subnet masking.  
v. Write the first usable host address and the last usable host address for each network.  
vi. What will be the ratio of usable host addresses to the unusable host address for the whole subnetting scheme?  
vii. Which network(s) have the most wasted addresses? Mention the names along with count.  
viii. Make/Draw the chart of wasted address space and used address space in a single chart mentioning the space for all the sub networks.

---


![Subnetting Scenario 1 diagram with five networks: netA (14 hosts), netB (28 hosts), netC (2 hosts), netD (7 hosts), netE (28 hosts), connected via routers](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[netA: 14 hosts] --> B((Router))
    B --> C[netB: 28 hosts]
    B --> D[netC: 2 hosts]
    D --> E((Router))
    E --> F[netD: 7 hosts]
    E --> G[netE: 28 hosts]
```

- The diagram shows two routers connected by a point-to-point link labeled `netC: 2 hosts`.
- Each router connects to two local networks: left router connects to `netA` and `netB`, right router connects to `netD` and `netE`.
- All network labels include the number of hosts required for subnetting.

</details>


**Figure1: Subnetting Scenario 1**

---

1 | 2
