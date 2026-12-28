# legacy-unsorted

Q3. (a) The number of data base queries processed by a computer in any 10 second interval is Poisson random variable $X$ with $\mu = 3$ queries. What is the probability that at least two queries will be processed in a 2 second interval?

Hint: Use $\mu = \lambda t$ in Poisson random variable.

Points (5)

(b) A continuous r.v $X$ has the CDF as follows:

$$
F_X(x) =
\begin{cases}
0, & x < 0 \\
\frac{2x^2}{3}, & 0 \le x \le 1 \\
-\frac{2}{3} + \frac{2}{3}\left(3x - \frac{x^2}{2}\right), & 1 < x \le 2 \\
1, & x > 2
\end{cases}
$$

Find (i) $f_X(x)$ (ii) $P(X < 1.5)$

Points (5)

(c) Find the characteristic function $\phi_X(t)$ of Uniform random variable having following PDF

$f(x) = \frac{1}{b-a}, \quad a \le x \le b$.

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
2x, & 0 < x < 1 \\
0, & \text{otherwise}
\end{cases}
$$

Find $P\left(X < \frac{1}{2} \mid \frac{1}{3} < X < \frac{2}{3}\right)$

Points (5)

Q5. Test two integrated circuits one after another. On each test, the possible outcomes are "a" (acceptable) and "r" (reject). Assume that all circuits are acceptable with probability 0.6 and that the outcomes of successive tests are independent. Count the number of acceptable circuits $X$, and count the number of tests before observing first reject $Y$. Draw tree diagram for the experiment and find the following:

(i) Joint PMF of $X$ and $Y$

(ii) $Cov(X,Y)$

(iii) Coefficient of correlation $\rho_{X,Y}$

Points (20)

Probability and Statistics MT 206

<!-- page 2 -->

Q4.  

(a) Let $ Y = a \cos(\omega t + X) $ where $ a, \omega, t $ are constants, and $ X $ is a uniform random variable in the interval $ (0, 2\pi) $. The random variable $ Y $ results from sampling the amplitude of a sinusoid with random phase $ X $. Find $ E\left[Y^2\right] $.  
Points (5)

(b) Find the characteristic function $ \phi_X(t) $ of exponential random variable having following PDF  
$$
f_X(x) = 
\begin{cases} 
\lambda e^{-\lambda x} & x \ge 0 \\
0 & \text{Elsewhere}
\end{cases}
$$  
Also find Mean and Variance using characteristic function.  
Points (10)

(c) Test two integrated circuits one after another. On each test, the possible outcomes are “a” (accept) and “r” (reject). Assume that all circuits are acceptable with probability 0.75 and that the outcomes of successive tests are independent. Count the number of rejected circuits $ X $, and count the number of tests before observing first accept $ Y $. Draw tree diagram for the experiment and find the following:  

(i) Joint PMF of $ X $ and $ Y $.  

(ii) $ \text{Cov}(X, Y) $  

(iii) Coefficient of correlation $ \rho_{XY} $.  
Points (15)

Q5.  

(a) The number of persons online per day to NUCES site are given below:  
Points (10)  
193  240  217  283  268  212  251  263  275  208  230  288  
259  225  252  236  243  247  280  234  250  236  277  218  
245  268  231  269  224  259  258  231  255  228  202  245  
246  271  249  255  265  235  243  219  255  245  238  257  
254  284  

Calculate the following:  

(i) Trimmed and Winsorized Mean of the above data.  

(ii) Bowley’s coefficient of skewness.  
Note: Standard trimming and winsorization is needed to obtain required results.

(b) The weights (in KGs) of the 120 male students at a university are given in the following frequency table:  

| Weight       | 45-52 | 53-60 | 61-68 | 69-76 | 77-84 | 85-92 |
|--------------|-------|-------|-------|-------|-------|-------|
| Frequency    | 28    | 25    | 19    | 20    | 18    | 10    |

Calculate coefficient of variation.  
Points (10)

(c) By method of least squares fit a curve of the form $ Y = aX^b $ to the following data in which $ Y $ represents the number of bacteria per unit volume existing in the culture at the end of $ X $ hours.  
Points (10)  

| X | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Y | 73 | 91 | 112 | 131 | 162 | 198 |

Probability and Statistics MT 206

<!-- page 3 -->

(c) To communicate one bit of information reliably, cellular phones transmit the same binary symbol 4 times. Thus the information “zero” is transmitted as 0000 and “one” is 1111. The receiver detects the correct information if 2 or more binary symbols are received correctly. What is the information error probability $P[E]$, if the binary symbol error probability is 0.1?

Points (10)

Q3. (a) An internet router can send packets via route 1 or route 2. The packet delays on each route are independent $\exp(\lambda)$ random variables, and so the difference in delay between route 1 and route 2, denoted by $X$, has a laplacian ($\lambda$) density. Find $P(-3 \le X \le -2 \text{ or } 0 \le X \le 3)$.

Note: The PDF of Laplacian random variable is  
$f_X(x) = \frac{\lambda}{2} e^{-\lambda |x|}, \quad -\infty < x < \infty$

Points (10)

(b) Let $N$ be the number of times a computer polls a terminal until the terminal has a message ready for transmission. If we suppose that the terminal produces messages according to a sequence of independent Bernoulli trials, the $N$ has a geometric distribution. Find the mean of $N$.

Points (10)

(c) The density function of $X$ is given by  
$f(x) = \begin{cases} a + bx^2, & 0 \le x \le 1 \\ 0, & \text{otherwise} \end{cases}$

If $E[X] = \frac{3}{5}$, find $a$ and $b$?

Hint: Use definition of PDF and definition of expected value of random variable to find the required values.

Points (10)

Q4. (a) Let $X$ have zero mean and unit variance, and put $Y = 3X$. Find the following:

(i) Correlation between $X$ and $Y$, i.e. $E(XY)$  

(ii) Covariance $\text{Cov}(X,Y) = \sigma_{XY}$  

(iii) Coefficient of correlation $\rho_{XY}$

Points (15)

(b) Test two integrated circuits one after another. On each test, the possible outcomes are “a” (acceptable) and “r” (reject). Assume that all circuits are acceptable with probability 0.75 and that the outcomes of successive tests are independent. Count the number of acceptable circuits $X$, and count the number of tests before observing first reject $Y$. Draw tree diagram for the experiment and find the following:

(i) Joint PMF of $X$ and $Y$  

(ii) Coefficient of correlation $\rho_{XY}$

Points (15)

Probability and Statistics MT 206
