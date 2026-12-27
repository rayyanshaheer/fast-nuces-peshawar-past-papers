# 2024-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Comp. Modeling and Simulation (CS4041)**  
Date: 23<sup>rd</sup> September, 2024  
Course Instructor(s)  
Sara Rehmat  

Sessional-I Exam  
Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 4  



Attempt all the questions.  

---

**CLO 1: Understand basic concepts of Computer Modeling and Simulation.**  

**Q1: Give short answers to the following questions:**  
[marks: 2*5=10]  

a. Differentiate between modeling and simulation.  

b. Do Conway’s Game of Life and Langton’s Loops represent complex systems? Justify your answer.  

c. Differentiate between live and virtual simulation.  

d. Why we study numerical methods to solve Malthusian population growth model when its analytical solution exists?  

e. Briefly describe how we can use NetLogo to model and simulate unconstrained growth model.  

---

**CLO 2: Apply different modeling and simulation techniques to different types of real-world systems.**  

**Q2: A population of rabbits in a forest has an initial size of 100 rabbits, with a carrying capacity M of 500 rabbits. The instantaneous growth rate r is 0.1 per month. The population growth is modeled by the following equation:**  
[marks: 5+2=7]  

$$
\frac{dP}{dt} = rP\left(1 - \frac{P}{M}\right)
$$

a. Use Euler’s method with a step size $\Delta t = 1$ month to estimate the population after 2 months.  

b. Why the result by the Euler method is not as accurate as that by the analytical method?  

---

**Q3: Consider the given cellular automata where shaded cell represents 1 and non-shaded represents 0:**  
[marks: 5]  

  

Fall 2024  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

a. Apply rule 184 on this automata for three iterations.  

b. Is rule 184 deterministic or random? Justify your answer.

---

**CLO 3: Analyze the results of simulation by using simulation tools.**

**Q4: Consider the following code written in NetLogo:**  
[marks: 2*4=8]

```text
to setup
  clear-all
  create-turtles 20 [
    setxy random-xcor random-ycor
    set color blue
  ]
  reset-ticks
end

to go
  ask turtles [
    rt random 360
    forward 2
  ]
  ask patches [
    if count turtles-here > 1 [ set pcolor red ]
  ]
end
```

Answer the following questions based on the given code:

a. If you increase the number of turtles to 50, what do you predict will happen to the number of red patches? Why?

b. What is the purpose of `set pcolor red` in the code? What does it represent in the simulation?

c. Plot the number of red patches against time. Give reasons if the plot should be exponential, linear or constant.

d. What does the red color of patches represent in terms of turtle interactions? How might this be used to model real-world phenomena such as crowding or social gatherings?

---

Fall 2024  
Department of Computer Science
