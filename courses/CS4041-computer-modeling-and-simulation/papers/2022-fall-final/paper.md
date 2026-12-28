# 2022-fall-final

surprised to see that 70 of the crew were actually within 12 steps to the left or right, and that all of them was alive and safe, though in sorry shape.

Based on the analysis of the Random Walk we have covered, give reasons for the following questions:

a. Why were the 70 sailors within 12 steps to the left or right? Why not more or less than 70 sailors?

b. Why were the majority of sailors within 12 steps to the left or right? Why not more or less than 12 steps?

**Question 5:**  

[Marks: 8+6=14]

a. Assume that `rand` is a random floating-point number from 0.0 up to 1.0 and that `INT` is a function that returns the integer part of a number. For each exercise, write an expression to return a random number in the given interval:

i. random floating-point number from 6.0 up to, but not including, 26.0  
ii. random floating-point number from 35.8 up to, but not including, 73.4  
iii. random floating-point number from -8.0 up to, but not including, 4.0  
iv. random integer between 6 and 26, inclusive.

b. Suppose we are performing a simulation involving a radioactive substance with initial mass 0.1 mg and decay rate 0.1.

i. Give the probability density function.  
ii. Using 0.754 as a uniformly distributed random number between 0.0 and 1.0, determine a random number to 3 decimal places in this exponential distribution.

**Question 6:**  

[Marks: 6]

Consider a sky diver falling from a stationary helicopter under the influence of gravity and air friction. She is wearing a parachute that opens at certain time. Draw a System Dynamics diagram to model the fall of the sky diver. (Hint: You have to adjust the skydiving model discussed in the class so that the parachute opening depends on time, not height above the ground.)

**Question 7:**  

[Marks: 8+2+2=12]

a. Using Runge-Kutta 4 (RK-4) method, find the next value of the population whose rate of change is given by the logistic equation:

$$
\frac{dP}{dt} = 0.5\left(1 - \frac{P}{1000}\right)P \quad \text{with} \quad P_0 = 0 \quad \text{and} \quad \Delta t = 2
$$

b. The relative error for the first value of population $P_1$ from part a, when the exact solution is:

$$
P(t) = \frac{10}{0.01 + 0.49 \, e^{-0.5t}}
$$

c. What order of the time step is the relative error of RK-4 method? What does the order signify about the accuracy of the RK-4 method as compared to the accuracy of the Euler method?

**Question 8:**  

[Marks: 3+3+1=7]

Consider the following linear congruential random number generator:

$$
r_0 = 8697 \\
r_n = (229r_{n-1} - 1) \mod 349, \quad \text{for } n > 0
$$
