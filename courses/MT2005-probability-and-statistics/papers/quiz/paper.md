# quiz

Q2 (a) Two candidates X and Y in BSCS sixth semester obtained the following marks in five subjects. Which of the candidate showed a more consistent performance?  
Hint: Use coefficient of mean deviation for the conclusion.  
Points (10)

| Paper       | I  | II | III | IV | V  |
|-------------|----|----|-----|----|----|
| Student X   | 58 | 49 | 76  | 80 | 47 |
| Student Y   | 39 | 38 | 86  | 72 | 75 |

(b) The mean and standard deviation of a sample of 20 observations were found to be 75 and 2.5 respectively. On checking the original figures, it was discovered that one observation which was actually 76, was copied down as 67. Find the correct mean and standard deviation.  
Points (10)

<!-- page 2 -->

$$  
P_{X}(n) =  
\begin{cases}  
0.1 & n = 0 \\  
0.3 & n = 1,2,3 \\  
0 & \text{otherwise}  
\end{cases}  
$$

Voice calls cost 25 cents each and data calls cost 40 cents each. T cents is the cost of the three telephone calls monitored in the experiment. Find,

a) PMF of T i.e. $P_T(t)$. (4)

b) Mean of T i.e. $E(T)$. (2)

---

Q 7. (Marks 6)

a. A frog hops about on 7 lily pads (Fig. 2a). The number next to arrows show the probabilities with which, at the next jump, it jumps to a neighboring lily pad (and when out-going probabilities sum to less than 1 he stays where he is with the remaining probability). Write the transition Matrix.


![Diagram of 7 lily pads with transition probabilities](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[1] -->|1| B[2]
    A -->|1/2| C[3]
    B -->|1/2| B
    B -->|1/2| C
    C -->|1/2| C
    C -->|1/4| D[4]
    D -->|1/2| D
    D -->|1/4| E[5]
    D -->|1| F[6]
    E -->|1/2| G[7]
    E -->|1/2| F
    F -->|1/2| E
    G -->|1| G
```

- Nodes represent lily pads labeled 1 through 7.
- Directed edges with fractional weights indicate transition probabilities between lily pads.
- Node 1 has a frog icon, suggesting it is the starting position.
- Self-loops (e.g., on nodes 2, 3, 4, 7) indicate probability of staying on the same lily pad.

</details>


Fig. 2a


![Graph of region S in the xy-plane](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Region S
        A[1,1] --> B[1,4]
        B --> C[2,4]
        C --> D[2,3]
        D --> E[3,3]
        E --> F[3,2]
        F --> G[2,2]
        G --> H[2,1]
        H --> A
    end
```

- The region S is a polygonal shape with vertices at (1,1), (1,4), (2,4), (2,3), (3,3), (3,2), (2,2), and (2,1), forming a "T"-like or "plus"-like shape.
- The x-axis ranges from 0 to 3, and the y-axis ranges from 0 to 4, with integer tick marks.
- The region is shaded and labeled "S" inside.

</details>


Fig. 2b

---

Q 8 (Marks 6)

The joint PDF of the random variable X and Y is a constant c on the set S and zero outside as shown in Fig. 2b above. Determine the value of c and the marginal PDFs of X and Y.

---

Q(x) Table (Note. Sum of first row value and first column value give the exact value of x and the corresponding Q value can be read from the Table. For example the highlighted value in the Table is Q(0.33)

| x | 0.00 | 0.01 | 0.02 | 0.03 | 0.04 | 0.05 | 0.06 | 0.07 | 0.08 | 0.09 |
|---|------|------|------|------|------|------|------|------|------|------|
| 0.000 | .5000 | .4960 | .4920 | .4880 | .4840 | .4801 | .4761 | .4721 | .4681 | .4641 |
| .1000 | .4602 | .4562 | .4522 | .4483 | .4443 | .4404 | .4364 | .4325 | .4286 | .4247 |
| .2000 | .4207 | .4168 | .4129 | .4090 | .4052 | .4013 | .3974 | .3936 | .3897 | .3859 |
| .3000 | .3821 | .3783 | .3745 | .3707 | .3669 | .3632 | .3594 | .3557 | .3520 | .3483 |
| .4000 | .3446 | .3409 | .3372 | .3336 | .3300 | .3264 | .3228 | .3192 | .3156 | .3121 |
| .5000 | .3085 | .3050 | .3015 | .2981 | .2946 | .2912 | .2877 | .2843 | .2810 | .2776 |
| .6000 | .2743 | .2709 | .2676 | .2643 | .2611 | .2578 | .2546 | .2514 | .2483 | .2451 |
| .7000 | .2420 | .2389 | .2358 | .2327 | .2296 | .2266 | .2236 | .2206 | .2177 | .2148 |
| .8000 | .2119 | .2090 | .2061 | .2033 | .2005 | .1977 | .1949 | .1922 | .1894 | .1867 |
| .9000 | .1841 | .1814 | .1788 | .1762 | .1736 | .1711 | .1685 | .1660 | .1635 | .1611 |
| 1.000 | .1587 | .1562 | .1539 | .1515 | .1492 | .1469 | .1446 | .1423 | .1401 | .1379 |
| 1.100 | .1357 | .1335 | .1314 | .1292 | .1271 | .1251 | .1230 | .1210 | .1190 | .1170 |
| 1.200 | .1151 | .1131 | .1112 | .1093 | .1075 | .1056 | .1038 | .1020 | .1002 | .9833E-01 |
| 1.300 | .9680E-01 | .9510E-01 | .9342E-01 | .9176E-01 | .9012E-01 | .8851E-01 | .8691E-01 | .8534E-01 | .8379E-01 | .8226E-01 |
| 1.400 | .8076E-01 | .7927E-01 | .7780E-01 | .7636E-01 | .7493E-01 | .7353E-01 | .7215E-01 | .7078E-01 | .6944E-01 | .6811E-01 |
| 1.500 | .6681E-01 | .6552E-01 | .6426E-01 | .6301E-01 | .6178E-01 | .6057E-01 | .5938E-01 | .5821E-01 | .5705E-01 | .5592E-01 |
| 1.600 | .5480E-01 | .5370E-01 | .5262E-01 | .5155E-01 | .5050E-01 | .4947E-01 | .4845E-01 | .4746E-01 | .4648E-01 | .4551E-01 |
| 1.700 | .4457E-01 | .4363E-01 | .4272E-01 | .4182E-01 | .4093E-01 | .4006E-01 | .3920E-01 | .3836E-01 | .3754E-01 | .3673E-01 |
| 1.800 | .3593E-01 | .3515E-01 | .3438E-01 | .3362E-01 | .3288E-01 | .3216E-01 | .3144E-01 | .3074E-01 | .3005E-01 | .2938E-01 |
| 1.900 | .2872E-01 | .2807E-01 | .2743E-01 | .2680E-01 | .2619E-01 | .2559E-01 | .2500E-01 | .2442E-01 | .2385E-01 | .2330E-01 |
| 2.000 | .2275E-01 | .2222E-01 | .2169E-01 | .2118E-01 | .2068E-01 | .2018E-01 | .1970E-01 | .1923E-01 | .1876E-01 | .1831E-01 |
| 2.100 | .1786E-01 | .1743E-01 | .1700E-01 | .1659E-01 | .1618E-01 | .1578E-01 | .1539E-01 | .1500E-01 | .1463E-01 | .1426E-01 |
| 2.200 | .1390E-01 | .1355E-01 | .1321E-01 | .1287E-01 | .1255E-01 | .1222E-01 | .1191E-01 | .1160E-01 | .1130E-01 | .1101E-01 |
| 2.300 | .1072E-01 | .1044E-01 | .1017E-01 | .9903E-02 | .9642E-02 | .9387E-02 | .9137E-02 | .8894E-02 | .8656E-02 | .8424E-02 |
| 2.400 | .8198E-02 | .7976E-02 | .7760E-02 | .7549E-02 | .7342E-02 | .7143E-02 | .6947E-02 | .6756E-02 | .6569E-02 | .6387E-02 |
| 2.500 | .6210E-02 | .6037E-02 | .5868E-02 | .5703E-02 | .5543E-02 | .5386E-02 | .5234E-02 | .5085E-02 | .4940E-02 | .4799E-02 |

---

Probability and Random Processes

<!-- page 3 -->

Q3. (a) The number of data base queries processed by a computer in any 10 second interval is Poisson random variable $X$ with $\mu = 5$ queries. What is the probability that at least two queries will be processed in a 2 second interval?

Hint: Use $\mu = \lambda t$ in Poisson random variable.

Points (5)

(b) A continuous r.v $X$ has the CDF as follows:

$$
F_X(x) =
\begin{cases}
0; & x < 0 \\
\frac{2x^2}{5}; & 0 < x \le 1 \\
-\frac{3}{5} + \frac{2}{5}\left(3x - \frac{x^2}{2}\right); & 1 < x \le 2 \\
1; & x > 2
\end{cases}
$$

Find (i) $f_X(x)$ (ii) $P(|X| < 1.5)$

Points (5)

(c) Find the characteristic function $\phi_X(t)$ of Uniform random variable having following PDF

$$
f(x) = \frac{1}{b-a}, \quad a \le x \le b.
$$

Also find $E(X)$ and $Var(X)$ by using characteristic function.

Points (10)

Q4. (a) The duration of long distance telephone calls is found to be exponentially distributed with mean of 3 minutes. What is the probability that a call will last in more than 5 minutes?

Hint: Use $E(X) = \frac{1}{\lambda}$, also use the pdf of exponential r.v $X$

Points (5)

(b) What is the expectation of the number of failures preceding the first success in an infinite series of independent trials with constant probability of success?

Hint: Use definition of expectation for discrete random variable.

Points (5)

(c) A random variable $X$ is of continuous type with pdf

$$
f(x) =
\begin{cases}
2x; & 0 < x < 1 \\
0; & \text{otherwise}
\end{cases}
$$

Find $P\left(X \le \frac{1}{2} \mid \frac{1}{3} \le X \le \frac{2}{3}\right)$

Points (5)

Q5. Test two integrated circuits one after another. On each test, the possible outcomes are "a" (acceptable) and "r" (reject). Assume that all circuits are acceptable with probability 0.6 and that the outcomes of successive tests are independent. Count the number of acceptable circuits $X$, and count the number of tests before observing first reject $Y$. Draw tree diagram for the experiment and find the following:

(i) Joint PMF of $X$ and $Y$.

(ii) $Cov(X,Y)$.

(iii) Coefficient of correlation $\rho_{X,Y}$.

Points (20)

Probability and Statistics MT 206
