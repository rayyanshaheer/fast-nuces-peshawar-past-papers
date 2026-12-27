# 2019-fall-final

# National University
of Computer & Emerging Sciences FAST Peshawar

**Examination:** Final Term  
**Total Marks:** 120, **Weightage:** 50  
**Date:** 9th December, 2019  
**Instructor:** Dr. Mubashir Qayyum  

---

**Course:** Probability & Stats (MT 206)  
**Program:** BSCS  
**Semester:** Fall - 2019  
**Time Allowed:** 3:00 hours  

---

**NOTE:** Attempt all questions.

---

## Q1.

**(a)** Draw a neat and clean histogram for the distribution of earning in thousands given below:  
Points (10)

| Earnings | 18-25 | 25-40 | 40-46 | 46-50 | 50-60 | 60-70 | 70-75 |
|----------|-------|-------|-------|-------|-------|-------|-------|
| Workers  | 35    | 25    | 28    | 30    | 20    | 18    | 5     |

**(b)** By multiplying each of the numbers 3, 6, 2, 1, 7, 5 by 2 and then adding 5, we obtained 11, 17, 9, 7, 19, 15. What is the relation between the variances and the means for the two sets of data? Verify those relations.  
Points (10)

**(c)** The discharges of a capacitor through a resistance give the following results:  
Points (10)

| t (Seconds) | 3   | 7   | 11  | 15  |
|-------------|-----|-----|-----|-----|
| v (volts)   | 9.1 | 8.5 | 7.5 | 6.7 |

Fit the curve $ v = ae^{bt} $ by method of least square. Also estimate $ v $ when $ t = 20 $ seconds.

---

## Q2.

**(a)** A machine produces photo detectors in pairs. Test show that the first photo detector is acceptable with probability $ \frac{3}{5} $. When the first photo detector is acceptable, the second photo detector is acceptable with probability $ \frac{4}{5} $. Otherwise, if the first photo detector is defective, the second photo detector is acceptable with probability $ \frac{2}{5} $.  
Points (10)

(i) What is the probability that both photo detectors in a pair are defective?  

(ii) What is the probability that at least one photo detector of a pair is acceptable?  
**Hint:** Draw tree diagram of the experiment to calculate the required probabilities.

**(b)** In the circuit, given below, the switches open and close independently and randomly. The probability that the particular switch is closed is "0.4", which is same for all switches. Find the probability of finding closed path from P to Q.  
Points (10)


![Circuit diagram with switches A11, A12, A21, A22, A31, A32 connected between points P and Q](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    P --> A11
    A11 --> A12
    A12 --> B1
    B1 --> A21
    A21 --> B2
    B2 --> A22
    A22 --> B3
    B3 --> A31
    A31 --> A32
    A32 --> Q

    subgraph B1
        A21
        A22
    end

    subgraph B2
        A31
        A32
    end
```

- Nodes A11, A12, A21, A22, A31, A32 represent switches with bidirectional arrows indicating possible open/closed states.
- The diagram shows a linear chain of switches from point P to point Q, with two rectangular blocks (B1 and B2) containing pairs of switches (A21/A22 and A31/A32) arranged vertically.
- The path from P to Q requires all switches to be closed (conducting) to form a continuous closed path.

</details>


---

Probability and Statistics MT 206
