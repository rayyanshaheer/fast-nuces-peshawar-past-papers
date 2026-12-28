# fall-sessional-2-mabashir-qeyywan

**Name:**  
**Program:** BSCS  
**Semester:** Fall – 13  
**Time Allowed:** 3:00 hours  
**Course:** Probability & Stats (MT 206)  
**Examination:** Final Term  
**Total Marks:** 100, Weightage: 50%  
**Instructor:** Mubashir Qayyum  

---

**NOTE:** Attempt all questions.

---

**Q1.**  
**(a)** Two candidates Jason and Tom at the BSCS (Hons) Examination obtained the following marks in eight papers. Which of the candidate showed a more consistent performance?  
**Points (10)**

| Paper | I  | II | III | IV | V  | VI | VII | VIII |
|-------|----|----|-----|----|----|----|-----|------|
| Jason | 58 | 49 | 76  | 80 | 47 | 72 | 61  | 59   |
| Tom   | 39 | 38 | 86  | 72 | 75 | 69 | 57  | 49   |

**Hint:** Use relative measure of variability to check the consistency of the data. Note that you need to try one of the stronger measures.

**(b)** Calculate skewness in the data given in Q1 (a) by Bowley’s coefficient of skewness and comment on the result.  
**Points (5)**

**(c)** By method of least squares fit a curve of the form $ Y = aX^b $ to the following data on the unit cost in dollars of producing certain electronic components and the number of units produced.  
**Points (10)**

| Lot size (X) | 50   | 100  | 250  | 500  | 1000 |
|--------------|------|------|------|------|------|
| Unit cost (Y)| 108  | 53   | 24   | 9    | 5    |

---

**Q2.**  
**(a)** In the circuit, given below, the switches open and close independently and randomly. The probability that the particular switch is closed is “$ p $” which is same for all switches. Find the probability of finding closed path from 1 to 2.  
**Points (10)**


![Circuit diagram with switches A1 to A7, nodes 1 and 2, and parallel/series connections](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A1[1] --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H[2]

    subgraph Parallel Block 1
        B --> A2
        B --> A3
        B --> A4
        A2 --> D
        A3 --> D
        A4 --> D
    end

    subgraph Parallel Block 2
        D --> A5
        D --> A6
        A5 --> E
        A6 --> E
    end

    E --> A7
    A7 --> H
```

- Nodes 1 and 2 are the start and end points of the circuit.
- Switches A1, A2, A3, A4, A5, A6, A7 are shown as open in the diagram.
- The circuit consists of series and parallel connections: A1 in series with a parallel block (A2, A3, A4), then in series with another parallel block (A5, A6), then in series with A7 to reach node 2.

</details>


**Note:** A1 up to A7 are switches shown open in the circuit.  
**Hint:** Use addition law for two and three events. Also use the definition of independent events.

**(b)** Computer programs are classified by the length of the source code and by the execution time. Programs with more than 150 lines in the source code are big (B), programs with ≤150 lines are little (L). Fast programs (F) run in less than 0.1 seconds. Slow programs (W) require at least 0.1 seconds. Monitor a program executed by a computer. Observe the length of the source code and the run time. The probability model for this experiment contains the following information:  
$ P[LF] = 0.5 $, $ P[BF] = 0.2 $ and $ P[BW] = 0.2 $. Calculate the following probabilities:  

(i) $ P[W] $  

(ii) $ P[B] $  

(iii) $ P(W \cup B) $  
**Points (10)**

---

**Probability and Statistics MT 206**
