# final

# National University

Program: BS (CS)  
Semester: Spring-2021  
Time Allowed: 03 hours  
Course: Computer Modeling and Simulation (CS421)  

Examination: Final  
Total Marks: 65 Weightage: 50  
Date: 6th July, 2021  
Instructor Name: Sam Rehmat  

---

**NOTE:** Attempt all questions.

---

## Q:1: Markov chains play an important role in online search. PageRank is an algorithm used by Google Search to rank websites in their search engine results. PageRank is a way of measuring the importance of website pages.

[3+1+1+2+2+1 = 10 marks]

The theory behind PageRank is that pages that are linked to more often are more important and useful; identifying those that are linked to more often about a topic helps identify the pages that should be presented as most pertinent in a search.

Suppose we have 4 web pages that contain links to each other. We call the pages A, B, C, D.

- From page A, 30% of people link to page B, 50% link to page C, and 20% link to page D.
- From page B, 50% of people link to page A and 50% link to page D.
- From page C, 10% of people link to page B, 70% link to page C, and 20% link to page D.
- From page D, 20% of people link to page A, 40% to page B, 10% to page C, and 30% link to page D.

(In this example, when a page links to itself, it means that a person viewing the page stays at that page and does not link to another page.)

### a. Draw a markov chain representing the web pages and the links between them.  
[3]

### b. Write the transition matrix.  
[1]

### c. What is the highest power that we need to check to determine if T is a regular Markov chain?  
[1]

### d. Is this a regular Markov chain? Explain how you determined that.  
[2]

### e. Find the equilibrium vector and write a sentence summarizing the long term distribution of visits to these sites based on this model.  
[2]

### f. In the equilibrium vector, the state with the highest probability has the highest “Page-rank” and as the probabilities decrease, the ranking decreases. Indicate the order of the ranking, from highest Page rank to lowest Page rank, of these 4 pages.  
[1]

---

## Q:2: In elementary Cellular Automata (CA), we have a total of 256 rulesets starting from rule 0 to rule 255. Based on a specific ruleset, you can then draw the graphical representation of a CA starting from generation '0'. Consider that the generation '0' is represented as shown below, where the black box indicates the cell value of 1 and the white box represents the cell value of 0.

[5+4+1=10 marks]


![A horizontal row of 7 cells, with the 4th cell (center) shaded black and the other 6 cells white, representing generation '0' of a CA](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| Cell 1 | Cell 2 | Cell 3 | Cell 4 | Cell 5 | Cell 6 | Cell 7 |
|--------|--------|--------|--------|--------|--------|--------|
| White  | White  | White  | [SHADED] | White  | White  | White  |
```

- The diagram consists of a single row of 7 equally sized rectangular cells.
- The 4th cell (center) is shaded black, while all others are white.
- This represents the initial state (generation '0') of a cellular automaton.

</details>


```text
[ ][ ][ ][■][ ][ ][ ]
```

```markdown
```

<!-- page 2 -->

Now the ruleset determines what the successive generations will be. Each of one you has to use the ruleset that matches the last three digits of your roll number. If your roll number is [REDACTED], you have to use rule 080 i.e. rule 80 for your elementary CA. If your roll number is [REDACTED], you’ll use rule 160. Those students whose last three digits of the roll number result into a number greater than 255, will use only two last digits. So someone with roll number [REDACTED] will use rule 96.

a. You have to draw 8 more generations of an elementary CA following the rules of your ruleset, representing 1 by black box and 0 by white box.  
[5]

b. Determine whether the elementary CA you have drawn is random or not. Justify your answer.  
[4]

c. What is meant by a complex system and why CAs are said to represent complex systems? Provide references for your answer.  
[1]

---

Q.3: A traffic light can be in any of the three colors: red, yellow or green at any instant of time. Using Petri Nets, model two traffic lights that won't change to green at the same time.  
[5 marks]

---

Q.4: Consider a single-server queue where the customers are served on a first-come, first-served priority rule. On average, 10 customers per hour arrive at the counter. Customer arrivals are best described using a Poisson distribution. The server can help an average of 8 customers per hour, with the service rate being described by an exponential distribution.  
[2+1+2+3+2+2=12 marks]

Calculate the following operating characteristics of the service system.

a. The average utilization of the person serving at the counter  
[2]

b. The average number of customers in the system  
[1]

c. The average time a customer spends in the system  
[2]

d. The probability of having more than 5 customers in the system  
[3]

e. Why the customer arrivals are described using Poisson distribution?  
[2]

f. What Kendall’s notation would you use for the above system and why?  
[2]

---

Q.5: The following equations model the change in the feelings of Romeo and Juliet over time. A positive value for dR/dt would mean that R(t) increases with time. Similarly, a negative value would mean R(t) decreases with time.  
[5+3=8 marks]

$$
\frac{dR}{dt} = aR + bJ
$$
$$
\frac{dJ}{dt} = cJ + dR
$$

a. Discuss how the feelings of Romeo and Juliet change over time for each of the following scenarios:  
[5]

i. a > 0, b > 0  
ii. a > 0, b < 0  
iii. a < 0, b > 0  
iv. a < 0, b < 0  
v. a = 0, c = 0

b. Draw a system dynamics diagram of the model using the notation and shapes discussed in the class.  
[3]

---

Q.6: Write the pseudocode for the Runge-Kutta 4 method.  
[5 marks]

<!-- page 3 -->

Q.7: Write a pseudocode that uses Monte Carlo method to find the area under the curves given by the following functions:

a. $\int_{0}^{\pi} \sin(x^2) \, dx$

b. $\int_{0}^{2\pi} (1 - x^{\sin x + 1}) \, dx$

[5+5=10 marks]

Q.8: Plants can produce chemicals that, when released to the soil, inhibit the growth of other plants. These chemicals can act by inhibiting respiration, photosynthesis, cell division, protein synthesis, mineral uptake, or altering the function of membranes. For instance, sandhill rosemary produces ceratiolin. This chemical washes from the leaves and degrades to hydrocinnamic acid, a compound that effectively inhibits seed germination of many competing species.

[5 marks]

Assume that this chemical is effective at germination inhibition with increasing concentrations. Assume the highest concentration released to be 60 ppm (parts per million) and that concentration decreases linearly from the tips of the outermost leaves (for periods without rain).

Model (using a system dynamics diagram) the inhibition of a competing plant species, where the effective concentrations of the toxin are between 20 ppm and 60 ppm.

The End
